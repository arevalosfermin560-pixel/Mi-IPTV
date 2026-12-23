#!/usr/bin/env python3
"""Mi-IPTV 3.0: dos catálogos y dos listas persistentes, publicación transaccional.
Sin dependencias externas de Python. Se requiere ffmpeg/ffprobe para pruebas.
El catálogo antiguo se conserva intacto como respaldo de migración.
"""
from __future__ import annotations
import argparse, copy, csv, datetime as dt, hashlib, html, io, json, os, re, signal, time
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, build_opener
import Motor_IPTV as m
import Fichas_Paraguay as fichas

ROOT=Path(__file__).resolve().parent
STATE=ROOT/'Estado_IPTV'
BASE=m.BASE
SCOPES={'Paraguay':('Catalogo_Paraguay.json','Paraguay_Solo.m3u'),
        'Internacional':('Catalogo_Internacional.json','Internacional.m3u')}
CONTROL=STATE/'Control.json'
SEED=ROOT/'Catalogo.json'
CONFIG=ROOT/'Fuentes_Paraguay.json'
LIVE=ROOT/'Paraguay.m3u'
HISTORY=ROOT/'Historial.csv'
REVIEW=ROOT/'_review'
MIN_PY=168
EXPECTED_GROUPS=30
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def jread(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def jwrite(p,d):m.atomic(p,json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n')
def clock():return int(time.time())
def bounded(seconds,fn,*args):
 # Hard wall-clock timeout on catalog/page downloads; a slow server cannot
 # monopolize the scheduler. This runs only in the main thread on Linux.
 def expire(signum,frame):raise TimeoutError('Tiempo máximo de consulta')
 previous=signal.signal(signal.SIGALRM,expire)
 signal.setitimer(signal.ITIMER_REAL,max(.1,seconds))
 try:return fn(*args)
 finally:signal.setitimer(signal.ITIMER_REAL,0);signal.signal(signal.SIGALRM,previous)
def part(c):return 'Paraguay' if c['group']=='Paraguay' else 'Internacional'
def rows(text):return list(m.parse(text))
def serialize(rs,epg=False):
 return '#EXTM3U'+(' x-tvg-url="'+BASE+'epg.xml"' if epg else '')+'\n'+''.join(r['header']+'\n'+r['url']+'\n' for r in rs)
def split(text):
 rr=rows(text)
 return {s:serialize([r for r in rr if ('Paraguay' if r['group']=='Paraguay' else 'Internacional')==s]) for s in SCOPES}
def scoped(d,s):
 out=copy.deepcopy({k:v for k,v in d.items() if k!='channels'})
 out['channels']=copy.deepcopy([c for c in d['channels'] if part(c)==s])
 # Original historical records remain in immutable Catalogo.json. Keep signal histories
 # and all current statuses in their own partitions; large legacy CSV not duplicated.
 out.pop('legacy_history_csv',None);out.pop('last_summary',None)
 if s!='Paraguay':out['new_channel_candidates']={}
 out['scope']=s
 return out
def source_config():
 cfg=jread(CONFIG)
 if cfg.get('version')!=1:raise ValueError('Versión de Fuentes_Paraguay no válida')
 return cfg
def validate_catalog(d,s,reference=None):
 if len(d['group_order'])!=EXPECTED_GROUPS or len(set(d['group_order']))!=EXPECTED_GROUPS or d['group_order'][0]!='Paraguay':
  raise ValueError('Orden de 30 categorías inválido')
 ids={};nums={};signal_keys=set()
 for c in d['channels']:
  if part(c)!=s or c['group'] not in d['group_order'] or c['id'] in ids:raise ValueError('Identidad o grupo duplicado/inválido')
  ids[c['id']]=c
  for obj in [c,*c['signals']]:
   n=obj.get('number')
   if not isinstance(n,int) or n<=0 or n in nums:raise ValueError('Número permanente inválido/duplicado')
   nums[n]=c['id']
   if obj is not c:
    key=(c['id'],obj['url'])
    if key in signal_keys:raise ValueError('Señal repetida dentro de la identidad')
    signal_keys.add(key)
 if s=='Paraguay' and len(ids)<MIN_PY:raise ValueError('Catálogo nacional incompleto')
 if reference:
  oldids={c['id']:c for c in reference['channels']}
  if not set(oldids)<=set(ids):raise ValueError('Se perderían identidades')
  for cid,c in oldids.items():
   new=ids[cid]
   if (c['number'],c['group'],c['name'])!=(new['number'],new['group'],new['name']):
    raise ValueError('Cambio de identidad o número permanente')
   new_signals={a['url']:a['number'] for a in new['signals']}
   if any(new_signals.get(a['url'])!=a['number'] for a in c['signals']):raise ValueError('Se perderían señales o números históricos')
 return set(nums),ids
def validate_pair(cats):
 na,ia=validate_catalog(cats['Paraguay'],'Paraguay')
 nb,ib=validate_catalog(cats['Internacional'],'Internacional')
 if set(ia)&set(ib):raise ValueError('ID repetido entre catálogos')
 if na&nb:raise ValueError('Colisión de numeración entre catálogos')
 if cats['Paraguay']['group_order']!=cats['Internacional']['group_order']:raise ValueError('Orden de categorías divergente')
def validate_list(text,cats,scope=None,require_all=True):
 if not text.startswith('#EXTM3U'):raise ValueError('Cabecera M3U ausente')
 rr=rows(text)
 if not rr or len(rr)!=sum(l.startswith('#EXTINF:') for l in text.splitlines()):raise ValueError('Lista vacía o incompleta')
 # Exactly one URL per entry, no orphan lines or arbitrary player directives.
 lines=[x for x in text.splitlines() if x.strip()]
 if len(lines)!=1+2*len(rr):raise ValueError('Líneas huérfanas o directivas inesperadas')
 ids={c['id']:c for d in cats.values() for c in d['channels']}
 numbers=set();urls=set();pyids=set();pyprimary=set();es=Counter()
 for r in rr:
  c=ids.get(r['tvg_id']);n=m.header_number(r['header']);u=r['url']
  if not c or c['group']!=r['group'] or (scope and part(c)!=scope):raise ValueError('Identidad M3U desconocida o grupo erróneo')
  if not n or n in numbers or u in urls:raise ValueError('Número o URL visible duplicado')
  numbers.add(n);urls.add(u)
  if m.event(r['name'],r['group']) or c.get('excluded') or not m.safe_url(u):raise ValueError('Evento, exclusión o URL no publicable')
  if m.placeholder(u):
   if c['group']!='Paraguay' or u!=BASE+m.screen_path(c) or n!=c['number']:raise ValueError('Pantalla SIN SEÑAL incorrecta')
  else:
   s=next((s for s in c['signals'] if s['url']==u),None)
   if not s or n not in (c['number'],s['number']):raise ValueError('Señal o número no registrado')
  if c['group']=='Paraguay':
   pyids.add(c['id'])
   if n==c['number']:pyprimary.add(c['id'])
  k=m.espn(c['name'])
  if k:es[k]+=1
 if any(v>cats['Paraguay']['config']['espn_limit'] for v in es.values()):raise ValueError('Más de 3 señales ESPN por canal')
 if scope!='Internacional' and require_all:
  required={c['id'] for c in cats['Paraguay']['channels'] if not c.get('excluded') and not m.event(c['name'],c['group'])}
  if required!=pyids or required!=pyprimary:raise ValueError('Identidad nacional sin entrada primaria')
 return rr
def guide(cats):
 # EPG independently refreshed; preserve previous successful cached information.
 # Merge only exact channel IDs, avoiding duplicate programmes across catalogs.
 root=m.ET.Element('tv');seen=set();programmes=0
 for d in cats.values():
  text=m.epg_text(d)
  if not text:continue
  allowed={c['id'] for c in d['channels']}
  for n in m.ET.fromstring(text):
   cid=n.get('channel') if n.tag=='programme' else n.get('id')
   if cid not in allowed:continue
   k=(n.tag,cid,n.get('start'),n.get('stop'),n.findtext('title'))
   if k in seen:continue
   seen.add(k);root.append(n);programmes+=n.tag=='programme'
 return '<?xml version="1.0" encoding="UTF-8"?>\n'+m.ET.tostring(root,encoding='unicode')+'\n' if programmes else ''
def combine(parts,cats):
 # Paraguay always first; international order preserved as saved.
 epg=guide(cats)
 return serialize(rows(parts['Paraguay'])+rows(parts['Internacional']),bool(epg))
def wait_map(text):
 return {urlsplit(r['url']).path.split('/Mi-IPTV/',1)[1]:m.clean(r['name']) for r in rows(text) if m.placeholder(r['url'])}
def actual_count(text):
 return sum(not m.placeholder(r['url']) for r in rows(text))
def mark_published(d,text):
 byid={c['id']:c for c in d['channels']};order=defaultdict(list)
 for r in rows(text):
  c=byid.get(r['tvg_id'])
  if not c or m.placeholder(r['url']):continue
  for s in c['signals']:
   if s['url']==r['url']:
    s['published_before']=True;order[c['id']].append(s['url'])
    if m.header_number(r['header'])==c['number']:c['stable_primary_url']=s['url']
    break
 for cid,urls in order.items():byid[cid]['stable_order']=urls
def same_snapshot(old,new):
 # Keep the old header on unchanged URL/identity/number, including its logo,
 # unless metadata has a different actual logo. Avoid pointless list churn.
 oldmap={(r['tvg_id'],r['url'],m.header_number(r['header'])):r for r in rows(old)}
 out=[]
 for r in rows(new):
  k=(r['tvg_id'],r['url'],m.header_number(r['header']))
  o=oldmap.get(k)
  if o and r['group']==o['group'] and r['name']==o['name'] and m.field(r['header'],'tvg-logo')==m.field(o['header'],'tvg-logo'):r=o
  out.append(r)
 return serialize(out)
def preserve_unchecked(old,new,touched,groups):
 # International checks only change identities that were actually serviced.
 # All other entries remain exactly as published, including ordering.
 fresh=defaultdict(list)
 for r in rows(new):fresh[r['tvg_id']].append(r)
 visited=set();out=[]
 for g in groups:
  for r in rows(old):
   if r['group']!=g:continue
   cid=r['tvg_id']
   if cid not in touched:out.append(r);continue
   if cid not in visited:out.extend(fresh.get(cid,[]));visited.add(cid)
  for cid,rr in fresh.items():
   if rr and rr[0]['group']==g and cid in touched and cid not in visited:out.extend(rr);visited.add(cid)
 return serialize(out)
def guarded(old,new,s):
 if not rows(new):return 'lista vacía'
 before=actual_count(old);after=actual_count(new)
 # Mass drop detection uses actual non-placeholder signals, not total M3U rows.
 threshold=max(3,int(before*(.15 if s=='Paraguay' else .03)))
 if before-after>threshold:return f'protección ante caída masiva: {before} → {after} señales; umbral {threshold}'
 return ''
def initialize(cfg):
 if not SEED.exists() or not LIVE.exists():raise ValueError('Falta el catálogo o la lista original; no se sustituye nada.')
 d=jread(SEED)
 if d.get('schema')!=3 or not d.get('migrated'):raise ValueError('Se necesita el catálogo consolidado 2.x del repositorio')
 cats={s:scoped(d,s) for s in SCOPES}
 validate_pair(cats)
 original=LIVE.read_text(encoding='utf-8-sig')
 parts=split(original)
 validate_list(original,cats)
 for s in SCOPES:mark_published(cats[s],parts[s])
 # Import only more recent measurements from the user's own preview on migration.
 by={(c['id'],sha(s['url'])):s for c in cats['Paraguay']['channels'] for s in c['signals']}
 for e in cfg.get('preview_evidence',{}).get('checks',[]):
  s=by.get((e['id'],e['url_sha256']))
  if s and s.get('approved') and e.get('last_check','')>s.get('last_check',''):
   for k in ('state','last_check','last_ok','failures','media','failure_since','stats','local_retest'):
    if k in e:s[k]=copy.deepcopy(e[k])
   if e['state']=='ok':s['consecutive_ok']=max(1,s.get('consecutive_ok',0));s.pop('failure_since',None)
 for e in cfg.get('preview_evidence',{}).get('samsung_reports',[]):
  sig=by.get((e['id'],e['url_sha256']))
  if sig and e['samsung_date']>sig.get('samsung_date',''):
   sig['samsung']=e['samsung'];sig['samsung_date']=e['samsung_date'];sig['local_retest']=True
 cats['Paraguay']['last_discovery']=0
 cats['Internacional']['last_discovery']=0
 return cats,parts,{'schema':1,'active':False,'discovery_credit':0,'installed_at':m.NOW(),'last_publication':sha(original)}
def load(cfg):
 if not CONTROL.exists():
  if STATE.exists() and any(STATE.iterdir()):raise ValueError('Estado parcial: no se reimporta silenciosamente')
  return (*initialize(cfg),True)
 ctl=jread(CONTROL)
 if ctl.get('schema')!=1:raise ValueError('Versión de estado incompatible')
 cats={s:jread(STATE/f[0]) for s,f in SCOPES.items()}
 parts={s:(STATE/f[1]).read_text(encoding='utf-8') for s,f in SCOPES.items()}
 validate_pair(cats)
 for s in SCOPES:validate_list(parts[s],cats,s)
 current=LIVE.read_text(encoding='utf-8-sig')
 if sha(current)!=ctl.get('last_publication') or split(current)!=parts:raise ValueError('La lista fue editada fuera del mantenimiento. Se conserva la publicación anterior.')
 return cats,parts,ctl,False

class SameSiteRedirect(m.PublicRedirect):
 def __init__(self,hosts):super().__init__();self.hosts=hosts
 def redirect_request(self,req,fp,code,msg,headers,newurl):
  if urlsplit(newurl).hostname not in self.hosts:raise ValueError('Redirección fuera del medio autorizado')
  return super().redirect_request(req,fp,code,msg,headers,newurl)
def fetch_page(url,hosts):
 m.public_dns(url)
 if urlsplit(url).hostname not in hosts:raise ValueError('Página fuera del medio')
 with build_opener(SameSiteRedirect(hosts)).open(Request(url,headers={'User-Agent':'MiIPTV/3.0 (public catalog)'}),timeout=8) as r:
  raw=r.read(1_500_001)
  if len(raw)>1_500_000:raise ValueError('Página demasiado extensa')
  return raw.decode('utf-8','replace'),r.geturl()
class MediaHTML(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.direct=[];self.frames=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag in ('video','source') and a.get('src'):self.direct.append(a['src'])
  if tag=='a' and a.get('href'):self.direct.append(a['href'])
  if tag=='iframe' and a.get('src'):self.frames.append(a['src'])
def parse_public_media(text,url,hosts):
 # Direct, unprotected media declared in official HTML. No scripts fetched,
 # no browser interception, no tokens, no referer/session impersonation.
 text=html.unescape(text).replace('\\/','/')
 parser=MediaHTML();parser.feed(text)
 links=set();embeds=set()
 for x in parser.direct:
  u=urljoin(url,x);p=urlsplit(u)
  if m.safe_url(u) and not p.query and not p.fragment and p.path.lower().endswith('.m3u8'):
   if p.hostname in hosts:links.add(u)
   else:embeds.add(p.hostname or '')
 # Some official pages expose direct URLs as literal configuration values.
 for x in re.findall(r'https?://[^\s"\'<>\\]+?\.m3u8(?=[\s"\'<>]|$)',text,re.I):
  p=urlsplit(x)
  if m.safe_url(x) and p.hostname in hosts and not p.query and not p.fragment:links.add(x)
 # Record external embed hosts for research only, not extract or follow.
 same=[]
 for x in parser.frames:
  u=urljoin(url,x);p=urlsplit(u)
  if m.safe_url(u) and not p.query and not p.fragment:
   if p.hostname in hosts:same.append(u)
   else:embeds.add(p.hostname or '')
 return links,same,sorted(x for x in embeds if x)
def official_scan(d,c,page,events):
 url=page['url'];st=m.source_stats(d,url);st['last_attempt']=m.NOW()
 host=urlsplit(url).hostname
 hosts={host,host.removeprefix('www.'),'www.'+host.removeprefix('www.'),*page.get('approved_hosts',[])}
 try:
  text,final=bounded(10,fetch_page,url,hosts)
  links,frames,embeds=parse_public_media(text,final,hosts)
  # Allow one explicit public iframe on the very same medium; no third-party player scraping.
  if not links and len(set(frames))==1 and frames[0]!=final:
   try:
    t,v=bounded(8,fetch_page,frames[0],hosts);a,_,b=parse_public_media(t,v,hosts);links|=a;embeds+=b
   except Exception:pass
  st['last']=m.NOW();st['errors']=0;st.pop('last_error',None);st['last_found']=len(links);st['embed_hosts']=sorted(set(embeds))
  count=0
  for u in sorted(links):
   existing=next((s for s in c['signals'] if s['url']==u),None)
   if existing and existing.get('revoked'):continue
   s=m.signal(c,u,source=url)
   if not s:continue
   if not existing:count+=1
   if len(links)==1 and page['type']=='official' and not c.get('identity_pending'):
    s['approved']=True;s['check_allowed']=True;s['approval_basis']='HLS directo único en página oficial registrada; requiere dos controles multimedia'
   if not existing:s['consecutive_ok']=0
  st['discoveries']+=count
  events.append([c['id'],c['name'],'','fuente_oficial','ok' if count else 'sin_novedad',f'{len(links)} HLS directos; {len(embeds)} referencias a reproductores externos'])
  return count
 except Exception as e:
  st['errors']+=1;st['last_error']=type(e).__name__
  events.append([c['id'],c['name'],'','fuente_oficial','error',type(e).__name__]);return 0
def origin_suffix(eid):
 match=re.search(r'\.([a-z]{2})(?:@[^ ]*)?$',str(eid or ''),re.I)
 return match.group(1).lower() if match else ''

def national_feed_rows(d,rr,source):
 # Country catalogs often describe broadcast coverage, not broadcaster origin.
 # Only explicit PY origin or exact prior national name/URL is admitted.
 names={m.norm(c['name']) for c in d['channels'] if not c.get('classification_hold')}
 urls={s['url'] for c in d['channels'] if not c.get('classification_hold') for s in c['signals']}
 result=[];foreign=unknown=0
 for r in rr:
  origin=origin_suffix(r.get('tvg_id'))
  if origin and origin!='py':foreign+=1;continue
  if origin=='py' or m.norm(m.identity_name('Paraguay',m.simple_name(r['name']))) in names or r['url'] in urls:
   result.append(r)
  else:
   unknown+=1
   d.setdefault('new_channel_candidates',{}).setdefault(m.digest(source['url']+'|'+r['name']),{'name':r['name'],'source':source['url'],'status':'Origen nacional sin verificar; candidato de catálogo','accepted':False})
 return result,foreign,unknown

def hold_foreign_placeholders(d,events):
 # Repair only the exact pattern of auto-imported, never-approved foreign
 # candidates; preserve identity, original group and all permanent numbers.
 # Do not touch any real previously published or Samsung-tested signal.
 changed=0
 for c in d['channels']:
  if c.get('excluded') or not re.fullmatch(r'PY-[a-f0-9]{16}',c['id']):continue
  origins={origin_suffix(eid) for eid in c.get('external_ids',[])}
  if not origins or '' in origins or 'py' in origins:continue
  ss=c.get('signals',[])
  if not ss or any(s.get('approved') or s.get('check_allowed') or s.get('samsung') or s.get('published_before') for s in ss):continue
  c['classification_hold']='foreign_broadcast_only'
  c['excluded']=True
  c['exclusion_reason']='Emisora extranjera en catálogo de cobertura paraguaya; sin señal autorizada/publicada. Se conserva íntegra.'
  events.append([c['id'],c['name'],'','clasificacion','registro_conservado','Origen externo '+','.join(sorted(origins))+'; ocultar solo marcador sin señal'])
  changed+=1
 return changed

def feed_scan(d,source,scope,events,deadline=None):
 u=source['url'];st=m.source_stats(d,u);st['last_attempt']=m.NOW()
 try:
  if deadline is not None and time.monotonic()>=deadline:return 0
  # Only known public catalog sources enabled in historical configuration.
  t=bounded(18 if deadline is None else min(18,max(.1,deadline-time.monotonic())),m.fetch,u)
  if not t.lstrip('\ufeff').startswith('#EXTM3U'):raise ValueError('No es M3U')
  rr=[r for r in rows(t) if ('Paraguay' if m.group_for(d,r,source)=='Paraguay' else 'Internacional')==scope]
  if scope=='Paraguay':
   rr,foreign,unknown=national_feed_rows(d,rr,source)
   st['foreign_rows_skipped']=foreign;st['origin_review']=unknown
  if not rr:
   st['last']=m.NOW();st['errors']=0;st['last_import']={};return 0
  # Cross-scope records are not allowed to approve an identity by mere URL.
  result=m.import_public_rows(d,rr,source,events)
  # Narrow evidence gate for the country-specific Nexonic catalog: identity
  # already matched by the importer, and only independently recorded owner hosts.
  # Other candidates remain unapproved, including unreviewed provider/CDN links.
  if scope=='Paraguay' and source.get('official_hosts_by_id'):
   for c in d['channels']:
    allowed=set(source['official_hosts_by_id'].get(c['id'],[]))
    if not allowed or c.get('identity_pending') or c.get('excluded'):continue
    for sig in c['signals']:
     p=urlsplit(sig['url'])
     if u not in sig.get('source_urls',[]) or sig.get('approved') or sig.get('revoked') or sig.get('options') or sig.get('identity_hold'):continue
     if p.hostname in allowed and not p.query and not p.fragment and p.path.lower().endswith('.m3u8') and m.safe_url(sig['url']):
      sig['approved']=True;sig['check_allowed']=True
      sig['approval_basis']='Catálogo público con correspondencia de dominio oficial investigada; requiere dos controles multimedia'
  st['last']=m.NOW();st['errors']=0;st.pop('last_error',None);st['last_import']=dict(result);st['discoveries']+=result['new_signals']
  events.append(['','','','fuente','ok',source['id']+': '+json.dumps(dict(result),ensure_ascii=False)])
  return result['new_signals']
 except Exception as e:
  st['errors']+=1;st['last_error']=type(e).__name__;events.append(['','','','fuente','error',source['id']+': '+type(e).__name__]);return 0
def source_due(stats,interval,now=None):
 # Keep retries bounded per source while rotating through unserved stations.
 now=clock() if now is None else now
 try:
  last=dt.datetime.fromisoformat(stats.get('last_attempt','').replace('Z','+00:00'))
  if last.tzinfo is None:last=last.replace(tzinfo=dt.timezone.utc)
  return now-last.timestamp()>=interval
 except (ValueError,TypeError,AttributeError):return True

def discover_py(d,cfg,events):
 start=time.monotonic();budget=int(cfg['national_discovery_budget_seconds'])
 deadline=start+budget;critical_deadline=start+budget*.45
 byid={c['id']:c for c in d['channels']};attempts=new=0
 revision_changed=d.get('national_source_revision')!=cfg.get('recovery_revision','')
 waiting={c['id'] for c in d['channels'] if not c.get('excluded') and not any(m.viable(sig,True) for sig in c['signals'])}
 # Do not share changes to the source registry across partitions.
 existing={f['id']:f for f in d.get('sources',[])}
 for f in cfg.get('national_feeds',[]):
  if f['id'] in existing:existing[f['id']].update(f)
  else:d.setdefault('sources',[]).append(copy.deepcopy(f))
 for p in cfg['official_pages']:
  c=byid.get(p['id'])
  if c:m.src(c,p['url'],p['type'])
 pages=[(byid[p['id']],p) for p in cfg['official_pages'] if p['type'] in ('official','provider') and p['id'] in byid and not byid[p['id']].get('excluded') and (revision_changed or source_due(m.source_stats(d,p['url']),21600))]
 # Missing channels first; oldest source in each tier. Cooldown prevents
 # the first few sources from monopolizing every scheduled cycle.
 pages.sort(key=lambda cp:(cp[0]['id'] not in waiting,m.source_stats(d,cp[1]['url']).get('last_attempt',''),cp[1]['type']!='official',cp[0]['id'],cp[1]['url']))
 critical=[(c,p) for c,p in pages if p['type']=='official' and c['id'] in fichas.CRITICAL and c['id'] in waiting]
 done=set()
 for c,p in critical:
  if time.monotonic()>=critical_deadline:break
  new+=official_scan(d,c,p,events);attempts+=1;done.add((c['id'],p['url']))
 for f in d.get('sources',[]):
  if time.monotonic()>=deadline:break
  if f.get('enabled') and f.get('type')=='m3u' and f.get('group')=='Paraguay' and (revision_changed or source_due(m.source_stats(d,f['url']),3600)):
   new+=feed_scan(d,f,'Paraguay',events,deadline);attempts+=1
 for c,p in pages:
  if time.monotonic()>=deadline:break
  if (c['id'],p['url']) in done:continue
  new+=official_scan(d,c,p,events);attempts+=1
 d['last_discovery']=clock()
 d['national_source_revision']=cfg.get('recovery_revision','')
 return new,attempts
def discover_int(d,cfg,events):
 feeds=[f for f in d.get('sources',[]) if f.get('enabled') and f.get('type')=='m3u' and f.get('group')!='Paraguay']
 if not feeds:return 0,0
 # One international feed per 19 national source attempts, rotating oldest-first.
 f=min(feeds,key=lambda f:m.source_stats(d,f['url']).get('last_attempt',''))
 n=feed_scan(d,f,'Internacional',events,time.monotonic()+cfg['international_discovery_budget_seconds'])
 d['last_discovery']=clock()
 return n,1
def all_numbers(d):
 return {x['number'] for c in d['channels'] for x in [c,*c['signals']] if x.get('number')}
def assign(d,other):
 # Reserve every number in the untouched partition, as well as retired numbers.
 saved=d.get('retired_numbers',[])
 d['retired_numbers']=sorted(set(saved)|all_numbers(other))
 try:m.numbers(d)
 finally:d['retired_numbers']=saved
def apply_reports(d,events,files):
 # Optional reports supplied by user: exact URL and, when provided, permanent number.
 byurl=defaultdict(list)
 for c in d['channels']:
  for s in c['signals']:byurl[s['url']].append((c,s))
 for path,kind in files:
  with path.open(encoding='utf-8-sig',newline='') as fh:reader=csv.DictReader(fh);data=list(reader)
  if not reader.fieldnames or 'url' not in reader.fieldnames:raise ValueError(path.name+': falta columna url')
  for r in data:
   matches=byurl.get(r.get('url','').strip(),[])
   if r.get('numero'):matches=[(c,s) for c,s in matches if str(s.get('number'))==r['numero'] or str(c.get('number'))==r['numero']]
   if len(matches)!=1:continue
   c,s=matches[0];date=r.get('fecha') or m.NOW()
   if kind=='samsung':
    state=(r.get('estado_samsung') or '').strip().casefold()
    state={'sí':'ok','si':'ok','no':'failed','solo audio':'audio_only','funciona':'ok','no funciona':'failed'}.get(state,state)
    if state not in ('ok','failed','audio_only','identity_pending') or date<s.get('samsung_date',''):continue
    s['samsung']=state;s['samsung_date']=date;s.pop('local_retest',None);s.pop('samsung_stale',None)
    if state=='ok' and s.get('approved'):
     s['state']='ok';s['failures']=0;s['last_ok']=m.NOW();s.pop('failure_since',None);s.pop('known_bad_initial',None)
   else:
    state=(r.get('status') or r.get('estado') or '').strip()
    if not state or state.casefold() in ('not tested','no probado'):continue
    s['external_checker']={'status':state,'date':date,'note':r.get('note','')}
   events.append([c['id'],c['name'],s['url'],kind,state,'Informe local por URL exacta'])
def report_files():
 return [(ROOT/f,k) for f,k in [('Prueba_Samsung.csv','samsung'),('Reporte_Checker.csv','checker_externo')] if (ROOT/f).exists()]
def mutate(old,other,oldlist,otherlist,cfg,s,quota,do_discovery,files,offline=False):
 d=copy.deepcopy(old);events=[];new=attempts=checked=recovered=0
 apply_reports(d,events,files)
 classified=hold_foreign_placeholders(d,events) if s=='Paraguay' else 0
 if s=='Paraguay':m.refresh_samsung(d)
 if not offline:
  if do_discovery:
   new,attempts=discover_py(d,cfg,events) if s=='Paraguay' else discover_int(d,cfg,events)
  assign(d,other)
  if quota:
   n,recovered,_,counts=m.check(d,events,scope=s,limit_override=quota,seconds_budget=660 if s=='Paraguay' else 65)
   checked=n
  if s=='Paraguay' and clock()-d.get('last_metadata',0)>=86400:
   bounded(45,m.metadata,d,events);bounded(45,m.epg,d,events)
  elif s=='Internacional' and quota and clock()-d.get('last_metadata',0)>=86400:
   bounded(45,m.metadata,d,events);bounded(45,m.epg,d,events)
 # Metadata can update logos and references but cannot rename any channel.
 assign(d,other);m.refresh_samsung(d);m.flag_identity(d)
 # A conflicting new URL may not displace the other partition's published row.
 other_urls={r['url'] for r in rows(otherlist) if not m.placeholder(r['url'])}
 for c in d['channels']:
  for sig in c['signals']:
   if sig['url'] in other_urls:
    if not sig.get('identity_hold'):sig['identity_hold']=True;sig['cross_scope_hold']=True
   elif sig.pop('cross_scope_hold',False):sig.pop('identity_hold',None)
 validate_catalog(d,s,old)
 newlist=m.render(d)[0]
 if s=='Internacional':
  touched={e[0] for e in events if e[0] and e[3] in ('checker','samsung','checker_externo')}
  newlist=preserve_unchecked(oldlist,newlist,touched,d['group_order'])
 newlist=same_snapshot(oldlist,newlist)
 return d,newlist,events,{'checked':checked,'recovered':recovered,'new_candidates':new,'sources_attempted':attempts,'foreign_placeholders_held':classified}
def summary(cats,parts,ctl,stats):
 p=cats['Paraguay'];rr=rows(parts['Paraguay']);liveids={r['tvg_id'] for r in rr if not m.placeholder(r['url'])}
 visible={(r['tvg_id'],r['url']) for r in rr if not m.placeholder(r['url'])}
 recent=historical=checker=0
 for c in p['channels']:
  for s in c['signals']:
   if (c['id'],s['url']) not in visible:continue
   if s.get('samsung')=='ok' and not s.get('samsung_stale'):recent+=1
   elif s.get('state')=='ok':checker+=1
   else:historical+=1
 py=stats.get('Paraguay',{}).get('checked',0);intl=stats.get('Internacional',{}).get('checked',0)
 foreign=sum(c.get('classification_hold')=='foreign_broadcast_only' for c in p['channels']);national=sum(not c.get('excluded') and not m.event(c['name'],c['group']) for c in p['channels'])
 return {'version':'3.1','checked_py':py,'checked_international':intl,'priority_py_percent':round(100*py/(py+intl),2) if py+intl else None,'py_channels':national,'py_catalog_total':len(p['channels']),'py_foreign_candidates_held':foreign,'py_with_url':len(liveids),'py_waiting':national-len(liveids),'py_samsung_recent':recent,'py_checker_only':checker,'py_historical_or_grace':historical,'national_entries':len(rr),'international_entries':len(rows(parts['Internacional'])),'visible_total':len(rr)+len(rows(parts['Internacional'])),'groups':dict(Counter(r['group'] for r in rr+rows(parts['Internacional']))),'maintenance':stats,'groups_configured':len(p['group_order']),'pending_approval':sum(not sig.get('approved') for d in cats.values() for c in d['channels'] for sig in c['signals'] if not c.get('excluded')),'local_retest':sum(bool(sig.get('local_retest')) for c in p['channels'] for sig in c['signals']),'espn_published':sum(bool(m.espn(r['name'])) for r in rr+rows(parts['Internacional'])),'active':ctl['active'],'warning':'URL visible no equivale a reproducción confirmada en Samsung.'}
def save(cats,parts,ctl,original,events,files,all_ok):
 validate_pair(cats);combined=combine(parts,cats);validate_list(combined,cats)
 STATE.mkdir(exist_ok=True)
 if original!=combined:
  m.atomic(STATE/'Lista_Anterior.m3u',original)
 for s,(catfile,listfile) in SCOPES.items():
  jwrite(STATE/catfile,cats[s]);m.atomic(STATE/listfile,parts[s])
 ctl['last_publication']=sha(combined);ctl['last_run']=m.NOW();jwrite(CONTROL,ctl)
 fichas.write(STATE/'Fichas_Paraguay.md',cats['Paraguay'],parts['Paraguay'],source_config(),ctl['last_run'])
 m.atomic(LIVE,combined)
 # History retained 30 days, counters in each catalog remain cumulative.
 if events:
  if HISTORY.exists() and HISTORY.stat().st_size:
   with HISTORY.open(encoding='utf-8-sig',newline='') as f:fields=next(csv.reader(f),[])
   if fields!=m.LOG_FIELDS and not (STATE/'Historial_Legado.csv').exists():
    m.atomic(STATE/'Historial_Legado.csv',HISTORY.read_text(encoding='utf-8-sig'))
  m.append_log(cats['Paraguay'],events);m.prune_log()
 # Never consume reports if one partition failed; exact replay is safe.
 if all_ok:
  for p,_ in files:p.unlink(missing_ok=True)
def artifacts(cats,parts,report):
 REVIEW.mkdir(exist_ok=True)
 m.review_artifacts(cats['Paraguay'],REVIEW)
 jwrite(REVIEW/'Resumen.json',report)
 fichas.write(REVIEW/'Fichas_Paraguay.md',cats['Paraguay'],parts['Paraguay'],source_config(),m.NOW())
 # Optional small list of only checker-verified national signals for local use.
 # It is not published as production, and includes previous Samsung rejections
 # only as explicit test candidates.
 verified=[]
 for c in cats['Paraguay']['channels']:
  for s in c['signals']:
   if s.get('state')=='ok' and s.get('approved') and not s.get('revoked') and not s.get('identity_hold') and m.safe_url(s['url']):
    verified.append({'header':m.render_header(c,s,alt=1),'url':s['url']})
 seen=set();verified=[r for r in verified if not (r['url'] in seen or seen.add(r['url']))]
 m.atomic(REVIEW/'Paraguay_Checker_OK.m3u',serialize(verified))
def run(mode,offline=False):
 cfg=source_config();cats,parts,ctl,initial=load(cfg)
 if mode=='maintain' and (initial or not ctl['active']):
  print('Mantenimiento en pausa: ejecutar activate una sola vez.');return False
 if mode=='restore':
  previous=STATE/'Lista_Anterior.m3u'
  if initial or not previous.exists():raise ValueError('No hay lista anterior disponible')
  old=LIVE.read_text(encoding='utf-8-sig');candidate=previous.read_text(encoding='utf-8')
  restored=split(candidate)
  held={c['id'] for c in cats['Paraguay']['channels'] if c.get('classification_hold')=='foreign_broadcast_only'}
  restored['Paraguay']=serialize([r for r in rows(restored['Paraguay']) if r['tvg_id'] not in held])
  present={r['tvg_id'] for r in rows(restored['Paraguay'])}
  extra=[{'header':m.render_header(c,wait=True),'url':BASE+m.screen_path(c)} for c in cats['Paraguay']['channels'] if c['id'] not in present and not c.get('excluded') and not m.event(c['name'],c['group'])]
  restored['Paraguay']=serialize(sorted(rows(restored['Paraguay'])+extra,key=lambda r:m.header_number(r['header'])))
  validate_list(combine(restored,cats),cats)
  ctl['active']=False
  for s in SCOPES:mark_published(cats[s],restored[s])
  save(cats,restored,ctl,old,[],[],True)
  report=summary(cats,restored,ctl,{'restore':{'status':'lista anterior restaurada; mantenimiento pausado'}})
  artifacts(cats,restored,report);print(json.dumps(report,ensure_ascii=False,indent=2));return True
 if mode=='republish':
  report=summary(cats,parts,ctl,{})
  artifacts(cats,parts,report);print(json.dumps(report,ensure_ascii=False,indent=2));return not initial
 original=LIVE.read_text(encoding='utf-8-sig')
 events=[];stats={};all_ok=True;files=report_files()
 if mode=='activate':ctl['active']=True
 if mode=='pause':ctl['active']=False
 if mode in ('activate','maintain','preview'):
  for s in SCOPES:
   other='Internacional' if s=='Paraguay' else 'Paraguay'
   reference=cats[s];baseline=parts[s]
   quota=228 if s=='Paraguay' else min(12,stats.get('Paraguay',{}).get('checked',0)//19)
   # Continue rotating recovery searches at every scheduled opportunity
   # while national waiting screens exist; stable-list discovery stays periodic.
   waiting_national=s=='Paraguay' and any(m.placeholder(r['url']) for r in rows(baseline))
   interval=1200 if waiting_national else 3600*cfg['discovery_interval_hours']
   due=clock()-reference.get('last_discovery',0)>=interval
   if s=='Paraguay' and cfg.get('recovery_revision')!=reference.get('national_source_revision'):due=True
   if s=='Internacional':due=due and ctl.get('discovery_credit',0)>=19
   try:
    candidate,newlist,ev,info=mutate(reference,cats[other],baseline,parts[other],cfg,s,quota,due,files,offline)
    trial={**cats,s:candidate};validate_pair(trial)
    # Keep the scope's own state even if only the LIST changes are held.
    # A proposal is checked together with the other unchanged list before commit.
    reason=guarded(baseline,newlist,s)
    if not reason:
     try:
      validate_list(newlist,trial,s)
      validate_list(combine({**parts,s:newlist},trial),trial)
     except ValueError as e:reason=str(e)
    if reason:
     # New national identities must still be visible in the baseline; if not,
     # keep the complete old catalog to avoid a partial migration.
     try:validate_list(baseline,trial,s)
     except ValueError:candidate=reference
     info['status']='retenido';info['reason']=reason;all_ok=False
    else:
     parts[s]=newlist;mark_published(candidate,newlist);info['status']='aceptado'
    cats[s]=candidate;stats[s]=info;events.extend(ev)
    if s=='Paraguay':ctl['discovery_credit']=min(57,ctl.get('discovery_credit',0)+info['sources_attempted'])
    else:ctl['discovery_credit']=max(0,ctl.get('discovery_credit',0)-19*info['sources_attempted'])
   except Exception as e:
    # Country-level isolation: failure of one does not rewrite the other.
    all_ok=False;stats[s]={'status':'conservado','reason':type(e).__name__+': '+str(e)[:180],'checked':0,'sources_attempted':0}
    events.append(['','','','guardia','retenido',s+': '+type(e).__name__])
 validate_pair(cats);validate_list(combine(parts,cats),cats)
 report=summary(cats,parts,ctl,stats);artifacts(cats,parts,report)
 if mode=='preview':print(json.dumps(report,ensure_ascii=False,indent=2));return False
 save(cats,parts,ctl,original,events,files,all_ok)
 print(json.dumps(report,ensure_ascii=False,indent=2));return True
def site(force=False):
 cfg=source_config();cats,parts,ctl,initial=load(cfg)
 if initial:return False
 combined=LIVE.read_text(encoding='utf-8-sig');validate_list(combined,cats)
 epg=guide(cats);waits=wait_map(combined)
 # Version includes the two independent endpoints as well as the combined playlist.
 version=sha(m.manifest(combined,epg,waits)+'|3.0|'+sha(parts['Paraguay'])+'|'+sha(parts['Internacional']))
 if not force:
  try:
   q='?rev='+str(clock())
   if m.fetch(BASE+'version.txt'+q).strip()==version and all(m.fetch(BASE+f+q)==t for f,t in [('Paraguay.m3u',combined),('Paraguay_Solo.m3u',parts['Paraguay']),('Internacional.m3u',parts['Internacional'])]):
    print('GitHub Pages ya contiene las tres listas validadas.');return False
  except Exception:pass
 folder=ROOT/'_site'
 m.prepare_site(combined,epg,waits,folder)
 for s,(_,filename) in SCOPES.items():m.atomic(folder/filename,parts[s])
 m.atomic(folder/'version.txt',version+'\n')
 # Verify that all placeholders exist, are nonempty and were generated before publishing.
 if any(not (folder/p).is_file() or (folder/p).stat().st_size<1024 for p in waits):raise ValueError('Pantalla de espera ausente: no publicar')
 for filename,text in [('Paraguay.m3u',combined),('Paraguay_Solo.m3u',parts['Paraguay']),('Internacional.m3u',parts['Internacional'])]:
  if (folder/filename).read_text()!=text:raise ValueError('Archivo Pages no coincide con lista validada')
 return True
def selftest():
 # Deterministic migration/format validation and safety checks, no network.
 cfg=source_config();cats,parts,ctl,initial=load(cfg)
 assert len(rows(parts['Paraguay']))>=MIN_PY
 dummy=serialize([{'header':'#EXTINF:-1,Prueba','url':'https://example.com/'+str(i)} for i in range(20)])
 assert guarded(dummy,'#EXTM3U\n#EXTINF:-1,Pendiente\n'+BASE+'sin_senal/1234567890123456.mp4\n','Paraguay')
 assert guarded(parts['Internacional'],'#EXTM3U\n','Internacional')
 try:validate_list(combine(parts,cats)+'https://invalid.example\n',cats)
 except ValueError:pass
 else:raise AssertionError('Aceptó URL huérfana')
 sample='<video src="/live/test.m3u8"></video><iframe src="https://external.example/player"></iframe><source src="https://example.com/secure.m3u8?token=x">'
 found,frames,embed=parse_public_media(sample,'https://example.com/watch',{'example.com'})
 assert found=={'https://example.com/live/test.m3u8'} and embed==['external.example']
 assert not parse_public_media('<video src="https://external.example/a.m3u8">','https://example.com/watch',{'example.com'})[0]
 s={'url':'https://example.com/a.m3u8','approved':True,'state':'ok','consecutive_ok':1}
 assert not m.viable(s,True);s['consecutive_ok']=2;assert m.viable(s,True);s['samsung']='failed';assert not m.viable(s,True)
 assert preserve_unchecked(parts['Internacional'],'#EXTM3U\n',set(),cats['Internacional']['group_order'])==parts['Internacional']
 report_text=fichas.render(cats['Paraguay'],parts['Paraguay'],cfg,m.NOW())
 assert report_text.count('\n### ')==len(cats['Paraguay']['channels'])
 assert fichas.health({}).startswith('Sin datos')
 assert origin_suffix('Telefuturo.py@SD')=='py' and origin_suffix('Foreign.us@South')=='us'
 sample_channel={'id':'PY-0123456789abcdef','name':'Ejemplo extranjero','group':'Paraguay','external_ids':['Example.us@SD'],'signals':[{'approved':False,'number':10,'url':'https://example.com/a.m3u8'}],'number':11}
 sample_cat={'channels':[sample_channel]}
 assert hold_foreign_placeholders(sample_cat,[])==1 and sample_channel['number']==11 and sample_channel['signals'][0]['number']==10
 assert sample_channel['excluded'] and sample_channel['classification_hold']=='foreign_broadcast_only'
 approved=copy.deepcopy(sample_channel);approved.pop('excluded');approved.pop('classification_hold');approved['signals'][0]['approved']=True
 assert hold_foreign_placeholders({'channels':[approved]},[])==0
 assert '&lt;' in fichas.safe('<script>')
 assert m.next_probe_seconds({'published_before':False,'consecutive_ok':1,'state':'ok'},15,True)==60
 assert m.next_probe_seconds({'published_before':True,'consecutive_ok':1,'state':'ok'},15,True)==15
 assert source_due({},21600,100000)
 assert not source_due({'last_attempt':'1970-01-02T00:00:00+00:00'},21600,100000)
 assert source_due({'last_attempt':'1970-01-01T00:00:00+00:00'},21600,100000)
 print('PRUEBAS OK: fichas técnicas, control de calidad y recuperación nacional.')
 print('PRUEBAS OK: migración, números, identidades, guardias, aislamiento, fuentes públicas, promoción en dos pruebas.')
def main():
 a=argparse.ArgumentParser();a.add_argument('mode',choices=['activate','maintain','preview','pause','restore','republish','site','selftest']);a.add_argument('--offline',action='store_true');a.add_argument('--force',action='store_true');args=a.parse_args()
 if args.mode=='selftest':selftest();return
 if args.mode=='site':
  changed=site(args.force);key='deploy'
 else:
  changed=run(args.mode,args.offline);key='persist'
 if os.getenv('GITHUB_OUTPUT'):
  with open(os.environ['GITHUB_OUTPUT'],'a') as f:f.write(f'{key}={str(bool(changed)).lower()}\n')
if __name__=='__main__':main()
