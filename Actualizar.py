#!/usr/bin/env python3
"""Mi-IPTV: migración conservadora, catálogo persistente y mantenimiento.
Python 3.11+, FFmpeg/ffprobe. No se necesitan dependencias pip.
"""
import argparse, csv, datetime as dt, hashlib, html, ipaddress, json, os, re, shutil, subprocess, time, unicodedata, gzip, io, socket, xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit, urljoin, quote
from urllib.request import Request, build_opener, HTTPRedirectHandler

ROOT=Path(__file__).resolve().parent
DB=ROOT/'Catalogo.json'; M3U=ROOT/'Paraguay.m3u'; LOG=ROOT/'Historial.csv'
BASE='https://arevalosfermin560-pixel.github.io/Mi-IPTV/'
LEGACY=['Actualizar_Individual.py','Canales.json','Canales_Adicionales.m3u','Candidatos.json','Catalogo_Paraguay_154.csv','Catalogo_Paraguay_Respaldo.json','Estado.csv','Estado.json','Grupos.py','Integrar.py','Internacional.json','Internacional.py','Paraguay_Alternativas_Aprobadas.m3u','Preferencias_Xuper.json','Registro_Senales.json','Verificar.py','Enlaces_Aprobados.m3u']
LOG_FIELDS=['fecha','id','canal','url','evento','estado','detalle']
NOW=lambda:dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
def digest(s):return hashlib.sha256(s.encode()).hexdigest()[:16]
def atomic(p,s):
 t=p.with_suffix(p.suffix+'.tmp');t.write_text(s,encoding='utf-8');t.replace(p)
def attr(h,k):
 m=re.search(r'(?:^|\s)'+re.escape(k)+r'="([^"]*)"',h);return m.group(1) if m else ''
def split_header(h):
 # comma outside quotes, including commas inside attribute values
 quoted=False
 for i,c in enumerate(h):
  if c=='"':quoted=not quoted
  elif c==',' and not quoted:return h[:i],h[i+1:]
 return h,''
def field(h,k):return attr(split_header(h)[0],k)
def clean(s):return re.sub(r'^\s*\d+\s*[-–.]\s*','',s).replace(' — SIN SEÑAL','').strip()
def base_name(s):return re.sub(r'\s*\((?:alternativa\s*\d+|nueva prueba)\)\s*$','',clean(s),flags=re.I).strip()
def norm(s):return re.sub(r'[^a-z0-9ñ]','', ''.join(c for c in unicodedata.normalize('NFKD',base_name(s).lower().replace('ñ','\ue000')) if not unicodedata.combining(c)).replace('\ue000','ñ'))
def safe_url(u):
 try:
  p=urlsplit(u); h=p.hostname or ''
  if p.scheme not in ('https','http') or not h or p.username or p.password or any(c in u for c in '\r\n'):return False
  if h=='localhost' or h.endswith(('.local','.internal')):return False
  if re.search(r'(?:[?&](?:token|auth|password|passwd|key|signature|session|jwt|hdnea|hdnts)=|/live/[^/]+/[^/]+/\d+\.(?:ts|m3u8)$)',u,re.I):return False
  try:
   if not ipaddress.ip_address(h).is_global:return False
  except ValueError:pass
  return True
 except ValueError:return False
def placeholder(u):return 'sin_senal/' in u.lower() or 'sin_senal.mp4' in u.lower()
def parse(text):
 h=None; opts=[]
 for l in text.splitlines():
  l=l.strip().lstrip('\ufeff')
  if l.startswith('#EXTINF:'):h=l;opts=[]
  elif h and l.startswith('#'):
   if l.startswith(('#EXTVLCOPT:','#KODIPROP:','#EXTHTTP:','#EXTGRP:')):opts.append(l)
  elif h and l:
   yield dict(header=h,url=l,options=opts,group=field(h,'group-title') or 'Desde Internet',name=clean(split_header(h)[1] or field(h,'tvg-name')),tvg_id=field(h,'tvg-id'))
   h=None;opts=[]
def read_m3u(p):return list(parse(p.read_text(encoding='utf-8-sig'))) if p.exists() else []
def channel_id(group,name):return ('PY-' if group=='Paraguay' else 'INT-')+digest(group+'|'+norm(name))
def index_channels(d):return {(c['group'],norm(c['name'])):c for c in d['channels']}
def channel(d,g,n,idx,header='',cid=''):
 key=(g,norm(n)); c=idx.get(key)
 if not c:
  c={'id':(cid if cid and not any(x['id']==cid for x in d['channels']) else channel_id(g,n)),'name':base_name(n),'group':g,'header':header,'sources':[],'signals':[],'aliases':[],'historical_records':[]};d['channels'].append(c);idx[key]=c
 if n not in c['aliases']:c['aliases'].append(n)
 if not c.get('header') and header:c['header']=header
 return c
def signal(c,u,**kw):
 if not safe_url(u) or placeholder(u):return None
 s=next((s for s in c['signals'] if s['url']==u),None)
 if s is None:
  s={'url':u,'approved':False,'state':'pending','last_check':'','failures':0,'last_ok':'','samsung':'','source':'','header':'','options':[]};c['signals'].append(s)
 for k,v in kw.items():
  if v is not None and (k not in s or not s[k] or k in ('published_before','approved')):s[k]=v
 s.setdefault('stats',{'ok':0,'fail':0});s.setdefault('source_urls',[])
 if kw.get('source') and kw['source'] not in s['source_urls']:s['source_urls'].append(kw['source'])
 return s
def src(c,u,kind='reference'):
 if safe_url(u) and not any(x['url']==u for x in c['sources']):c['sources'].append({'url':u,'kind':kind})

# Policy: discovery is limited to openly published lists and approved channel pages.
# No login, credentials, DRM bypass, headers impersonating a service, or guessing URLs.
EVENT = re.compile(r'\bespn\s*\+|\b(?:nfl|nba|mlb)\s+(?:pass|league pass|game pass|extra innings|event(?:o|s)?|\d+\s*[:@])|\b(?:nfl|nba|mlb)\b.*(?:\bvs\.?\b|\s@\s|\d{1,2}/\d{1,2})|\b(?:nfl|nba|mlb)\s*\d{1,2}\b|\b(?:espn|nfl|nba|mlb)\b.*\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\s+\d{1,2}\b',re.I)
def event(n,g=''):return bool(EVENT.search(n) or g.casefold() in ('espn+','nfl pass','nba pass','mlb pass'))
def espn(n):
 n=base_name(n).upper();n=re.sub(r'\[.*?\]|\([^)]*\)|\b(?:FULL\s*HD|FHD|UHD|HD|SD|4K)\b|(?<=\d)HD\b',' ',n);n=' '.join(n.split())
 if not re.search(r'\bESPN\b',n) or event(n):return ''
 if 'PREMIUM' in n:return 'ESPN PREMIUM'
 if 'OCHO' in n:return 'ESPN 8'
 m=re.search(r'\bESPN\s*([1-8])\b',n)
 if m:return 'ESPN '+m.group(1)
 if n=='ESPN':return 'ESPN 1'
 return n

def header_number(h):
 x=field(h,'tvg-chno') or (re.match(r'^\s*(\d+)\s*[-–.]',split_header(h)[1]) or [None,''])[1]
 return int(x) if str(x).isdigit() and int(x)>0 else 0

def add_row(d,idx,r,live=False):
 g=r['group']; n=r['name']; u=r['url']
 if g not in d['group_order']:raise RuntimeError('Grupo fuera del esquema: '+g)
 c=channel(d,g,n,idx,r['header'],r.get('tvg_id','') if g=='Paraguay' else '')
 eid=r.get('tvg_id','')
 if eid and eid not in c.setdefault('external_ids',[]):c['external_ids'].append(eid)
 if event(n,g):c['excluded']='evento temporal'
 if live:
  c.setdefault('live_headers',[])
  if r['header'] not in c['live_headers']:c['live_headers'].append(r['header'])
  # Prefer exact number and metadata of existing published main entry.
  if not c.get('live_primary') and not re.search(r'alternativa|nueva prueba',n,re.I):c['live_primary']=r['header']
 s=signal(c,u,header=r['header'],options=r['options'],source='Paraguay.m3u existente' if live else 'Archivo histórico')
 if s and live:
  s['published_before']=True;s['approved']=True
  s['live_header']=r['header']
  if s['state']=='pending' and not s.get('samsung'):s['state']='legacy'
  if c.get('excluded'):s['approved']=False
 if not s and not placeholder(u):
  c.setdefault('restricted_url_hashes',[])
  h=digest(u)
  if h not in c['restricted_url_hashes']:c['restricted_url_hashes'].append(h)
 return c

def rows_json(data):
 if isinstance(data,list):return [r for r in data if isinstance(r,dict)]
 if isinstance(data,dict):
  for k in ('channels','canales','signals','senales','records','candidates','candidatos'):
   if k in data and isinstance(data[k],(list,dict)):return rows_json(data[k])
  return [dict(v,_key=k) for k,v in data.items() if isinstance(v,dict)]
 return []

def migrate(d):
 live=read_m3u(M3U)
 if not live or not any(r['group']=='Paraguay' for r in live):raise RuntimeError('Paraguay.m3u ausente o inválido. No se publica.')
 current=list(dict.fromkeys(r['group'] for r in live)); allowed=d['group_order']
 if set(current)-set(allowed):raise RuntimeError('Grupos inesperados: '+str(set(current)-set(allowed)))
 d['group_order']=['Paraguay']+[g for g in current if g!='Paraguay']+[g for g in allowed if g not in current]
 idx=index_channels(d)
 # Import current repo, then known legacy catalogs. Existing published URLs are inherited only;
 # no new third-party or pay-TV links auto-approved from historical files.
 for r in live:add_row(d,idx,r,True)
 for f in ['Canales_Adicionales.m3u','Paraguay_Alternativas_Aprobadas.m3u','Enlaces_Aprobados.m3u']:
  for r in read_m3u(ROOT/f):
   if r['group'] in d['group_order']:add_row(d,idx,r)
 for f in ['Canales.json','Catalogo_Paraguay_Respaldo.json','Internacional.json','Registro_Senales.json','Candidatos.json','Estado.json']:
  p=ROOT/f
  if not p.exists():continue
  for r in rows_json(json.loads(p.read_text(encoding='utf-8-sig'))):
   n=r.get('nombre') or r.get('name') or r.get('canal');g=r.get('grupo') or r.get('group') or ('Paraguay' if f in ('Canales.json','Catalogo_Paraguay_Respaldo.json') else '')
   if not isinstance(n,str) or not g or g not in d['group_order']:continue
   c=channel(d,g,n,idx,r.get('cabecera',''),r.get('id','') if g=='Paraguay' else '')
   if r.get('pagina'):src(c,r['pagina'])
   if event(n,g):c['excluded']='evento temporal'
   if f in ('Canales.json','Catalogo_Paraguay_Respaldo.json') and r.get('numero') and not c.get('historic_number'):c['historic_number']=r['numero']
   urls=[r.get('principal'),r.get('url'),r.get('_key')]+(r.get('alternativas') if isinstance(r.get('alternativas'),list) else [])
   for u in urls:
    if isinstance(u,dict):u=u.get('url') or u.get('enlace')
    if isinstance(u,str):signal(c,u,source=f,header=r.get('cabecera',''),options=r.get('opciones',[]))
 for f in ['Catalogo_Paraguay_154.csv']:
  p=ROOT/f
  if p.exists():
   with p.open(encoding='utf-8-sig') as fh:
    for r in csv.DictReader(fh):
     lower={k.lower():v for k,v in r.items() if k};n=lower.get('canal') or lower.get('nombre') or lower.get('name')
     if n:
      c=channel(d,'Paraguay',n,idx);c.setdefault('historical_records',[])
      if r not in c['historical_records']:c['historical_records'].append(r)
 for c in d['channels']:
  for s in c['signals']:
   x=d.get('migration_checker',{}).get(s['url'])
   if x:
    s.setdefault('external_checker',x)
    if s.get('published_before') and s.get('samsung')!='ok' and str(x.get('status','')).lower() not in ('online','ok'):
     s['known_bad_initial']=True;s['state']='failed';s['failures']=max(1,s.get('failures',0))
   if c.get('excluded'):s['approved']=False
   # Seed previously confirmed Samsung sources may stay, not infer approval for other links.
   if not safe_url(s['url']):s['approved']=False;s['state']='restricted'
 d['migrated']=True
 d.pop('migration_checker',None)
 return len(live)

# Permanent numbers, with existing numbers reserved before assigning new ones.
def numbers(d):
 occupied={}; conflict=[]; reserved=set(d.get('retired_numbers',[]))
 # Retain prior assignments first. On initial migration, use published numbers, then historical.
 records=[]
 for c in d['channels']:
  records.append((c,c['id'],c.get('live_primary') or c.get('header',''),int(c.get('historic_number') or 0),0 if c.get('live_primary') else 1))
  for s in c['signals']:
   h=s.get('live_header') or s.get('header',''); num=header_number(h)
   # The primary URL can reuse the channel number (not separately displayed).
   records.append((s,c['id']+'|'+digest(s['url']),h,0,2 if s.get('live_header') else 3))
 for obj,key,h,hist,priority in records:
  if obj.get('number'):
   n=int(obj['number']);
   if n in occupied and occupied[n]!=key:raise RuntimeError('Número permanente duplicado: '+str(n))
   occupied[n]=key
 nextn=max([0,*occupied,*reserved,*[header_number(h) or hist for _,_,h,hist,_ in records]])+1
 for obj,key,h,hist,priority in sorted(records,key=lambda r:r[-1]):
  if obj.get('number'):continue
  n=header_number(h) or hist
  if n and n not in occupied and n not in reserved:obj['number']=n;occupied[n]=key
  else:
   if n and '|' not in key:conflict.append({'id':key,'requested':n,'assigned':nextn})
   obj['number']=nextn;occupied[nextn]=key;nextn+=1
 d['number_conflicts']=d.get('number_conflicts',[])+conflict

# HTTP discovery with size limits and rejection of private destinations/redirects.
def public_dns(u):
 if not safe_url(u):raise ValueError('URL no válida')
 p=urlsplit(u); ips=socket.getaddrinfo(p.hostname,p.port or (443 if p.scheme=='https' else 80),type=socket.SOCK_STREAM)
 if not ips or any(not ipaddress.ip_address(x[4][0]).is_global for x in ips):raise ValueError('Host no público')
class PublicRedirect(HTTPRedirectHandler):
 def redirect_request(self,req,fp,code,msg,headers,newurl):
  public_dns(newurl);return super().redirect_request(req,fp,code,msg,headers,newurl)
def fetch_bytes(u,limit=16_000_000):
 public_dns(u)
 with build_opener(PublicRedirect()).open(Request(u,headers={'User-Agent':'MiIPTV/1.0 (public catalog)'}),timeout=18) as r:
  raw=r.read(limit+1)
  if len(raw)>limit:raise ValueError('Fuente supera límite')
  return raw

def fetch(u):return fetch_bytes(u).decode('utf-8','replace')
def key_matches(d,r,group=None):
 eid=r.get('tvg_id','');n=norm(re.sub(r'\s*\(\d+p\)(?:\s*\[.*?\])?$', '', r['name'],flags=re.I))
 choices=[c for c in d['channels'] if not c.get('excluded') and (group is None or c['group']==group)]
 if eid:
  found=[c for c in choices if eid in c.get('external_ids',[]) or eid==c['id']]
  if len(found)==1:return found[0]
 # Cross-country name matches without a unique ID can be incorrect; only use names in explicit group.
 if group:
  found=[c for c in choices if norm(c['name'])==n or n in [norm(x) for x in c.get('aliases',[])]]
  if len(found)==1:return found[0]
 return None

def source_stats(d,u):return d.setdefault('source_stats',{}).setdefault(u,{'discoveries':0,'ok':0,'fail':0,'last':'','errors':0})
WORLD='Todos los países'
COUNTRIES={'py':'Paraguay','ar':'Argentina','bo':'Bolivia','br':'Brasil','cl':'Chile','co':'Colombia','ec':'Ecuador','pe':'Perú','uy':'Uruguay','ve':'Venezuela','mx':'México','us':'Estados Unidos','es':'España','cr':'Costa Rica','pa':'Panamá','do':'República Dominicana','hn':'Honduras','sv':'El Salvador','pr':'Puerto Rico','gt':'Centroamérica','ni':'Centroamérica','bz':'Centroamérica'}
THEMES={'general':'Desde Internet','undefined':'Desde Internet','movies':'Cine y series','series':'Cine y series','cinema':'Cine y series','sports':'Deportes','sport':'Deportes','education':'Cultura','documentary':'Cultura','culture':'Cultura','science':'Cultura','kids':'Infantil','children':'Infantil','news':'Noticias','music':'Música','religious':'Religioso','religion':'Religioso','entertainment':'Entretenimiento'}
# Commercial channels require channel-specific proof even when listed by a reviewed third party.
COMMERCIAL=re.compile(r'\b(?:espn|hbo|fox sports|tigo sports|tyc sports|dsports|tnt sports|bein sports|national geographic|nat geo|discovery channel|cinemax)\b',re.I)
def simple_name(n):
 n=re.sub(r'\s*\[(?:not 24/7|geo.blocked|offline|online)\]','',base_name(n),flags=re.I)
 return re.sub(r'\s*\((?:\d+p|\d+k|hd|sd|fhd|uhd)\)\s*$','',n,flags=re.I).strip()
# Match only the three explicitly reviewed Paraguayan aliases; never collapse
# channels of other countries or unrelated names by fuzzy matching.
def identity_name(g,n):
 n=simple_name(n)
 if g=='Paraguay':
  aliases={'telefuturoparaguay':'Telefuturo','unicanal':'Unicanal','abctv':'ABC TV'}
  key=norm(re.sub(r'\s*Ⓨ\s*$','',n))
  return aliases.get(key,n)
 return n
def country_for(r):
 eid=r.get('tvg_id',''); m=re.search(r'\.([a-z]{2})(?:@[^ ]*)?$',eid,re.I)
 country=field(r['header'],'tvg-country').split(';')[0].lower() or (m[1].lower() if m else '')
 return COUNTRIES.get(country,'')
def group_for(d,r,source):
 if source.get('group')=='Paraguay' or country_for(r)=='Paraguay' or norm(r['group'])==norm('Paraguay'):return 'Paraguay'
 if source.get('world'):return WORLD
 g=r['group']; n=norm(g)
 if g in d['group_order']:return g
 for allowed in d['group_order']:
  if norm(allowed)==n:return allowed
 if country_for(r):return country_for(r)
 return THEMES.get(n,WORLD)
def import_index(d):
 byurl={};byid=defaultdict(list);byname=defaultdict(list)
 for c in d['channels']:
  for s in c['signals']:byurl.setdefault(s['url'],(c,s))
  for eid in set([c['id'],*c.get('external_ids',[])]):
   if eid:byid[eid].append(c)
  byname[(c['group'],norm(identity_name(c['group'],c['name'])))].append(c)
 return byurl,byid,byname

def import_public_rows(d,rows,f,events=None,index=None):
 # Only direct public playlist entries; unreviewed or sensitive sources do not become playable automatically.
 byurl,byid,byname=index or import_index(d); result=Counter(); provenance=f.get('url') or f['id']; reviewed=f.get('approval')=='reviewed'
 for r in rows:
  g=group_for(d,r,f);original_name=simple_name(r['name']);name=identity_name(g,original_name);u=r['url'];eid=r.get('tvg_id','')
  result['rows']+=1
  if not name or placeholder(u):result['placeholder_or_empty']+=1;continue
  if event(name,r['group']):result['events']+=1;continue
  if not safe_url(u) or re.search(r'\.(?:apk|exe|zip|js)(?:[?#]|$)',u,re.I) or re.search(r'(?:^|\W)(?:radio|xxx|adult|18\+)(?:$|\W)',r['group'],re.I):
   result['restricted']+=1
   d.setdefault('import_flags',{}).setdefault(digest(u),{'name':name,'group':r['group'],'source':provenance,'reason':'URL restringida, no multimedia o requiere revisión'})
   continue
  if u in byurl:
   c,s=byurl[u]; result['already_known']+=1
   if provenance not in s.setdefault('source_urls',[]):s['source_urls'].append(provenance)
   if reviewed and not COMMERCIAL.search(name+' '+c['name']) and not s.get('revoked') and not r.get('options'):
    s['check_allowed']=True
    if not s.get('approved') and not c.get('identity_pending') and (norm(simple_name(c['name']))==norm(name) or eid in c.get('external_ids',[])):
     s['approved']=True;s['approval_basis']='Bloque de fuente pública revisada; requiere checker'
   continue
  # A stream requiring special player directives is retained but not auto-approved.
  matches=byid.get(eid,[]) if eid else []
  if len(matches)==1 and not matches[0].get('excluded'):c=matches[0]
  else:
   matches=byname.get((g,norm(name)),[])
   c=matches[0] if len(matches)==1 and not matches[0].get('excluded') else None
  if c is None:
   c={'id':channel_id(g,name),'name':name,'group':g,'header':r['header'],'sources':[],'signals':[],'aliases':[name],'historical_records':[], 'external_ids':[]}
   # Distinct external identities may share the same name; avoid ID collision.
   if any(z['id']==c['id'] for z in byname.get((g,norm(name)),[])):c['id']+='-'+digest(eid or u)
   d['channels'].append(c);byname[(g,norm(name))].append(c);result['new_channels']+=1
  if original_name not in c.setdefault('aliases',[]):c['aliases'].append(original_name)
  if eid and eid not in c.setdefault('external_ids',[]):c['external_ids'].append(eid);byid[eid].append(c)
  approved=reviewed and not COMMERCIAL.search(name+' '+c['name']) and not r.get('options') and not c.get('identity_pending')
  s=signal(c,u,header=r['header'],source=provenance,approved=approved)
  if s:
   s['check_allowed']=approved;s['approval_basis']='Bloque de fuente pública revisada; requiere checker' if approved else 'Revisar procedencia y autorización antes de comprobar/publicar'
   byurl[u]=(c,s);result['new_signals']+=1
 return result

def discover(d,events):
 new=0;idx=import_index(d)
 def source_rank(f):
  st=source_stats(d,f.get('url',''));return (st.get('ok',0)+1)/(st.get('ok',0)+st.get('fail',0)+2)
 def scan_feed(f):
  nonlocal new
  if not f.get('enabled') or f.get('type')!='m3u':return
  u=f['url'];st=source_stats(d,u)
  try:
   text=fetch(u)
   if not text.lstrip('\ufeff').startswith('#EXTM3U'):raise ValueError('No es M3U')
   rows=list(parse(text))
   if not rows:raise ValueError('Fuente vacía; se conserva catálogo anterior')
   result=import_public_rows(d,rows,f,events,idx);st['last']=NOW();st['errors']=0;st['last_import']=dict(result)
   st['discoveries']+=result['new_signals'];new+=result['new_signals']
   events.append(['','','','fuente','ok',f['id']+': '+json.dumps(dict(result),ensure_ascii=False)])
  except Exception as e:
   st['errors']+=1;st['last_error']=NOW();events.append(['','','','fuente','error',f['id']+': '+type(e).__name__])
 # Consult national sources before all other sources. Do not consume the
 # multimedia checking window with unbounded page discovery.
 national=[f for f in d.get('sources',[]) if f.get('enabled') and f.get('type')=='m3u' and f.get('group')=='Paraguay']
 remaining=[f for f in d.get('sources',[]) if f.get('enabled') and f.get('type')=='m3u' and f not in national]
 for f in sorted(national,key=source_rank,reverse=True):scan_feed(f)
 candidates=[]
 for c in d['channels']:
  if c.get('excluded') or c['group']!='Paraguay':continue
  for page in c.get('sources',[]):
   if page.get('kind') in ('official_direct','provider_direct'):
    candidates.append((c,page))
 # Official pages first; oldest attempt first within each class (rotating).
 candidates.sort(key=lambda x:(x[1].get('kind')!='official_direct',source_stats(d,x[1]['url']).get('last_attempt',''),-source_rank(x[1])))
 deadline=time.monotonic()+d['config'].get('py_discovery_seconds',180)
 for c,page in candidates:
  if time.monotonic()>=deadline:break
  u=page['url'];st=source_stats(d,u);st['last_attempt']=NOW()
  try:
   text=html.unescape(fetch(u)).replace('\\/','/')
   found={x for x in re.findall(r'https?://[^\s"\'<>\\]+?\.m3u8(?:\?[^\s"\'<>\\]*)?',text,re.I) if safe_url(x) and not urlsplit(x).query and urlsplit(x).hostname in page.get('approved_hosts',[])}
   st['last']=NOW();st['errors']=0
   for x in sorted(found):
    if not any(s['url']==x for s in c['signals']):new+=1;st['discoveries']+=1
    s=signal(c,x,source=u)
    if s and len(found)==1 and page.get('kind')=='official_direct' and page.get('auto_approve') and not c.get('identity_pending') and not s.get('revoked'):
     s['approved']=True;s.setdefault('approval_basis','Página oficial directa configurada; requiere prueba multimedia')
  except Exception as e:st['errors']+=1;events.append([c['id'],c['name'],'','fuente','error',type(e).__name__])
 # International discovery is lower priority; rotate feeds rather than
 # always exhausting a cycle on the world's largest list. No deletion.
 deadline=time.monotonic()+d['config'].get('international_discovery_seconds',25)
 for f in sorted(remaining,key=lambda f:(source_stats(d,f['url']).get('last_attempt',''),-source_rank(f))):
  if time.monotonic()>=deadline:break
  source_stats(d,f['url'])['last_attempt']=NOW()
  scan_feed(f)
 d['last_discovery']=int(time.time());return new

# Decoding checks (only approved public links); sample length and measured resolution, black/freeze/silence flags.
def probe(u,seconds=15,local=False):
 try:
  if not local:public_dns(u)
  common=['-hide_banner','-nostdin','-rw_timeout','7000000']
  protocols='http,https,tcp,tls,crypto' if not local else 'file,pipe,crypto'
  p=subprocess.run(['ffprobe','-hide_banner','-v','error','-rw_timeout','7000000','-protocol_whitelist',protocols,'-show_streams','-of','json',u],capture_output=True,text=True,timeout=18)
  if p.returncode:
   # A single missing/blocked stream is not evidence that its entire host is down.
   m=re.search(r'(?:HTTP error|Server returned|HTTP/\d(?:\.\d)?)\s*[: ]?\s*(\d{3})',p.stderr,re.I)
   if m:return 'failed',{'reason':'HTTP '+m[1],'http_status':int(m[1])}
   if re.search(r'connection refused|connection timed out|network is unreachable|temporary failure in name resolution|failed to resolve hostname',p.stderr,re.I):return 'failed',{'reason':'servidor no accesible'}
   return 'failed',{'reason':'ffprobe sin acceso o sin decodificación'}
  streams=json.loads(p.stdout).get('streams',[]);v=next((s for s in streams if s.get('codec_type')=='video'),{});a=next((s for s in streams if s.get('codec_type')=='audio'),{})
  info={'width':v.get('width',0),'height':v.get('height',0),'video_codec':v.get('codec_name',''),'audio_codec':a.get('codec_name','')}
  if not v or not a:return 'failed',{**info,'reason':'sin pista de video o audio'}
  p=subprocess.run(['ffmpeg',*common,'-loglevel','info','-protocol_whitelist',protocols,'-i',u,'-map','0:v:0','-map','0:a:0','-t',str(seconds),'-vf','blackdetect=d=2:pix_th=0.10,freezedetect=n=-60dB:d=3','-af','silencedetect=n=-50dB:d=3','-progress','pipe:1','-f','null','-'],capture_output=True,text=True,timeout=max(45,seconds+30))
  frames=max([int(x) for x in re.findall(r'^frame=\s*(\d+)',p.stdout,re.M)] or [0]);t=max([int(x) for x in re.findall(r'^out_time_us=(\d+)',p.stdout,re.M)] or [0])/1e6
  black=sum(map(float,re.findall(r'black_duration:([\d.]+)',p.stderr)))
  frozen=sum(map(float,re.findall(r'freeze_duration:\s*([\d.]+)',p.stderr)))
  silence=sum(map(float,re.findall(r'silence_duration:\s*([\d.]+)',p.stderr)))
  # Detect open-ended intervals at sample end too.
  for start,end,key in [('freeze_start','freeze_end','frozen'),('silence_start','silence_end','silence')]:
   starts=re.findall(start+r':\s*([\d.]+)',p.stderr);ends=re.findall(end+r':\s*([\d.]+)',p.stderr)
   if len(starts)>len(ends):
    if key=='frozen':frozen+=max(0,t-float(starts[-1]))
    else:silence+=max(0,t-float(starts[-1]))
  info.update({'sample_seconds':round(t,2),'frames':frames,'black_seconds':round(black,2),'freeze_seconds':round(frozen,2),'silence_seconds':round(silence,2)})
  if p.returncode or frames==0 or t<seconds*.85 or 'progress=end' not in p.stdout:return 'failed',{**info,'reason':'muestra incompleta o error de decodificación'}
  if max(black,frozen,silence)>=seconds*.8:return 'suspect',{**info,'reason':'muestra predominantemente negra, congelada o silenciosa; requiere revisión'}
  return 'ok',info
 except subprocess.TimeoutExpired:return 'failed',{'reason':'timeout'}
 except Exception as e:return 'failed',{'reason':type(e).__name__}

def refresh_samsung(d,now=None):
 now=now or dt.datetime.now(dt.timezone.utc)
 age_days=d['config'].get('samsung_confirmation_days',7)
 for c in d['channels']:
  if c['group']!='Paraguay':continue
  for s in c['signals']:
   sam=s.get('samsung')
   if sam=='ok':
    try:
     date=dt.datetime.fromisoformat(s.get('samsung_date','').replace('Z','+00:00'))
     if date.tzinfo is None:date=date.replace(tzinfo=dt.timezone.utc)
     stale=(now-date).total_seconds()>=age_days*86400
    except (ValueError,TypeError,AttributeError):stale=True
    s['samsung_stale']=stale
    if stale:s['local_retest']=True
   else:
    s.pop('samsung_stale',None)
    if s.get('approved') and s.get('state')=='ok' and sam in ('failed','audio_only','','pending',None):s['local_retest']=True

def viable(s,py):
 if not s.get('approved') or s.get('revoked') or s.get('identity_hold') or not safe_url(s['url']) or s.get('samsung') in ('failed','audio_only','identity_pending'):return False
 if s.get('samsung')=='ok':return True # Histórico: conservar hasta que Samsung confirme el fallo, sin contarlo como vigente.
 if s.get('state')=='ok':return True
 return bool(s.get('published_before') and s.get('failures',0)<3 and s.get('state') in ('legacy','failed','suspect') and not s.get('known_bad_initial'))

def rank(s):
 st=s.get('stats',{}); total=st.get('ok',0)+st.get('fail',0)
 return (s.get('samsung')=='ok' and not s.get('samsung_stale'),s.get('state')=='ok',(st.get('ok',0)+1)/(total+2),s.get('media',{}).get('height',0),s.get('last_ok',''),s['url'])

def check(d,events):
 cfg=d['config']; now=int(time.time());hosts=d.setdefault('host_stats',{});checked=0;recovered=0;browser_candidates=[];checked_groups=Counter()
 # National work first; no international check can consume a national slot.
 deadline=time.monotonic()+840
 with ThreadPoolExecutor(max_workers=cfg['workers']) as pool:
  for py,limit in [(True,cfg['py_batch']),(False,cfg['international_batch'])]:
   if not py:limit=min(limit,checked_groups['Paraguay']//19)
   rows=[(c,s) for c in d['channels'] if (c['group']=='Paraguay')==py and not c.get('excluded') for s in c['signals'] if (s.get('approved') or s.get('check_allowed')) and not s.get('revoked') and not s.get('identity_hold') and safe_url(s['url']) and s.get('samsung')!='identity_pending']
   rows.sort(key=lambda x:((0 if py and x[0]['id'] in ('PY-092','PY-017','PY-107') and x[1].get('state')!='ok' else 1),x[1].get('last_check',''),x[1].get('state')=='ok',x[0]['id'],x[1]['url']))
   pending=rows[:limit]
   while pending and time.monotonic()<deadline:
    wave=[];rest=[];seen=set()
    for c,s in pending:
     h=urlsplit(s['url']).hostname;hs=hosts.setdefault(h,{'streak':0,'until':0})
     if hs['until']>now:continue
     if h in seen or len(wave)>=cfg['workers']:rest.append((c,s));continue
     seen.add(h);wave.append((c,s))
    if not wave:break
    for (c,s),(state,detail) in zip(wave,pool.map(lambda t:probe(t[1]['url'],cfg['probe_seconds']),wave)):
     old=s.get('state');s['last_check']=NOW();s['state']=state;s['media']=detail;st=s.setdefault('stats',{'ok':0,'fail':0});h=urlsplit(s['url']).hostname;hs=hosts[h]
     if state=='ok':
      s['failures']=0;s['last_ok']=NOW();st['ok']+=1;hs.update(streak=0,until=0);s.pop('known_bad_initial',None);s.pop('failure_since',None)
      if s.get('samsung') in ('failed','audio_only'):s['local_retest']=True
      elif s.get('samsung')=='ok' and not s.get('samsung_stale'):s.pop('local_retest',None)
      if old in ('failed','suspect','pending'):recovered+=1
      if viable(s,c['group']=='Paraguay'):browser_candidates.append((c,s))
     else:
      s['failures']=s.get('failures',0)+1;st['fail']+=1
      # Do not treat frozen/silent content or missing tracks as host failure.
      if detail.get('reason') in ('timeout','servidor no accesible'):
       hs['streak']+=1
       if hs['streak']>=cfg['host_fail_limit']:hs['until']=now+60*cfg['host_cooldown_minutes'];hs['streak']=0
      s.setdefault('failure_since',NOW())
      try: persistent=(dt.datetime.now(dt.timezone.utc)-dt.datetime.fromisoformat(s['failure_since'])).total_seconds()>=7*86400
      except ValueError:persistent=False
      if s.get('samsung')=='ok' and persistent:s['local_retest']=True
     for u in s.get('source_urls',[]):
      if u.startswith(('http://','https://')):source_stats(d,u)['ok' if state=='ok' else 'fail']+=1
     events.append([c['id'],c['name'],s['url'],'checker',state,json.dumps(detail,ensure_ascii=False)]);checked+=1;checked_groups['Paraguay' if c['group']=='Paraguay' else 'Internacional']+=1
    pending=rest
 return checked,recovered,browser_candidates,checked_groups

# Optional browser check. Real browser origin is our own Pages URL (virtual route), no bypass of CORS/DRM.
def browser_check(rows,events,limit):
 try:
  from playwright.sync_api import sync_playwright
  hls=Path(os.environ.get('HLS_JS','/tmp/miiptv-browser/node_modules/hls.js/dist/hls.min.js'))
  if not hls.exists():return 0
  with sync_playwright() as p:
   browser=p.chromium.launch(headless=True,args=['--autoplay-policy=no-user-gesture-required'])
   count=0
   for c,s in rows[:limit]:
    page=browser.new_page();url=BASE+'browser-test.html';page.route(url,lambda route:route.fulfill(content_type='text/html',body='<video muted autoplay playsinline></video>'))
    try:
     page.goto(url,timeout=10000);page.add_script_tag(path=str(hls));page.evaluate('''u=>{let v=document.querySelector('video');if(u.includes('.m3u8')&&Hls.isSupported()){let h=new Hls();h.loadSource(u);h.attachMedia(v)}else{v.src=u}v.play().catch(()=>{})}''',s['url']);page.wait_for_function("document.querySelector('video').currentTime > 2 && document.querySelector('video').videoWidth > 0",timeout=18000);state='ok'
    except Exception:state='failed_or_unsupported'
    finally:page.close()
    s['browser']={'state':state,'date':NOW(),'scope':'Chromium; no sustituye Samsung ni CieloWeb'};events.append([c['id'],c['name'],s['url'],'browser',state,'Prueba en Chromium']);count+=1
   browser.close();return count
 except Exception as e:events.append(['','','','browser','unavailable',type(e).__name__]);return 0

# Metadata by exact ID, never guess cross-country identities; XMLTV merged only on explicit ID matches.
def metadata(d,events):
 try:
  channels=json.loads(fetch(d['metadata']['channels_url']));logos=json.loads(fetch(d['metadata']['logos_url']))
  byid={x['id']:x for x in channels if x.get('id')};bylogo=defaultdict(list)
  for x in logos:
   if x.get('channel') and safe_url(x.get('url','')):bylogo[x['channel']].append(x)
  for c in d['channels']:
   ids=[x for x in c.get('external_ids',[]) if x in byid]
   if len(ids)!=1:continue
   eid=ids[0];x=byid[eid];c['metadata_ref']=eid
   if c['group']=='Paraguay' and x.get('country') not in ('PY',None,''):c['identity_warning']='El ID externo no coincide con Paraguay; revisar';continue
   candidates=sorted(bylogo[eid],key=lambda x:(bool(x.get('in_use')),x.get('width') or 0),reverse=True)
   if candidates:c['logo']=candidates[0]['url']
   if x.get('website'):src(c,x['website'],'reference')
 except Exception as e:events.append(['','','','metadata','error',type(e).__name__])
 d['last_metadata']=int(time.time())

def epg(d,events):
 # Retain last successful per-source filtered guide inside Catalogo.json to avoid new root files.
 ids={}
 for c in d['channels']:
  if c.get('excluded'):continue
  for eid in set([c['id'],*c.get('external_ids',[])]):ids.setdefault(eid,set()).add(c['id'])
 known_ids={c['id'] for c in d['channels']}
 for src_ in d.get('metadata',{}).get('epg_sources',[]):
  if not src_.get('enabled'):continue
  try:
   raw=fetch_bytes(src_['url'],32_000_000)
   if raw[:2]==b'\x1f\x8b':
    with gzip.GzipFile(fileobj=io.BytesIO(raw)) as z:raw=z.read(100_000_001)
   if len(raw)>100_000_000:raise ValueError('EPG demasiado grande')
   if b'<!ENTITY' in raw.upper():raise ValueError('XML con entidades')
   tree=ET.fromstring(raw);out=ET.Element('tv');matched=set();mapping=src_.get('id_map',{})
   for node in tree.findall('channel'):
    old=node.get('id','');target=mapping.get(old);matches=ids.get(old,set())
    if not target and len(matches)==1:target=next(iter(matches))
    if not target or target not in known_ids:continue
    node.set('id',target);out.append(node);matched.add(old);mapping={**mapping,old:target}
   n=0
   for node in tree.findall('programme'):
    old=node.get('channel','')
    if old not in matched:continue
    node.set('channel',mapping[old]);out.append(node);n+=1
   if n:src_['cached_xml']=ET.tostring(out,encoding='unicode');src_['last_ok']=NOW();src_['matches']=len(matched);src_['programmes']=n
   else:events.append(['','','','EPG','no_match','Sin IDs coincidentes'])
  except Exception as e:events.append(['','','','EPG','error',type(e).__name__])

def epg_text(d):
 root=ET.Element('tv');ids=set();programmes=set();nodes=[]
 for s in d.get('metadata',{}).get('epg_sources',[]):
  if not s.get('enabled') or not s.get('cached_xml'):continue
  t=ET.fromstring(s['cached_xml'])
  for n in t.findall('channel'):
   if n.get('id') not in ids:ids.add(n.get('id'));root.append(n)
  for n in t.findall('programme'):
   k=(n.get('channel'),n.get('start'),n.get('stop'),n.findtext('title'))
   if k not in programmes:programmes.add(k);nodes.append(n)
 for n in nodes:root.append(n)
 return '<?xml version="1.0" encoding="UTF-8"?>\n'+ET.tostring(root,encoding='unicode')+'\n' if nodes else ''

# Reports: optional transient uploads, matched only by exact URL, never by position.
def import_reports(d,events):
 idx=defaultdict(list)
 for c in d['channels']:
  for s in c['signals']:idx[s['url']].append((c,s))
 consumed=[]
 for file,kind in [('Reporte_Checker.csv','checker_externo'),('Prueba_Samsung.csv','samsung')]:
  p=ROOT/file
  if not p.exists():continue
  with p.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
  if not rows or 'url' not in rows[0]:raise RuntimeError(f'{file}: requiere columna url')
  for r in rows:
   for c,s in idx[r.get('url','').strip()]:
    if kind=='checker_externo':
     state=r.get('status',r.get('estado',''));
     if state.strip().casefold() in ('','not tested','no probado'):continue
     s['external_checker']={'status':state,'date':r.get('fecha') or NOW(),'note':r.get('note','')}
    else:
     state=r.get('estado_samsung','').strip().lower();state={'si':'ok','sí':'ok','funciona':'ok','no':'failed','no funciona':'failed','solo audio':'audio_only','solamente audio':'audio_only'}.get(state,state)
     if state not in ('ok','failed','audio_only','identity_pending'):continue
     s['samsung']=state;s['samsung_date']=r.get('fecha') or NOW();s.pop('local_retest',None);s.pop('samsung_stale',None)
     if state=='ok' and (s.get('approved') or r.get('autorizado','').lower() in ('si','sí','true')):s['approved']=True;s['state']='ok';s['failures']=0;s['last_ok']=NOW();s.pop('known_bad_initial',None);s.pop('failure_since',None)
    events.append([c['id'],c['name'],s['url'],kind,state,'Importado por URL exacta'])
  consumed.append(p)
 return consumed

# Build the published M3U; stable numbers and category order, exact URL deduplication.
def set_attr(h,k,v):
 v=str(v).replace('"','').replace('\n',' ').replace('\r',' ');pat=r'\s'+re.escape(k)+r'="[^"]*"'
 return re.sub(pat,lambda _: ' '+k+'="'+v+'"',h) if re.search(pat,h) else h+' '+k+'="'+v+'"'
def screen_path(c):return 'sin_senal/'+digest(c['id']+'|'+c['name'])+'.mp4'
def render_header(c,s=None,alt=False,wait=False):
 h=(s or {}).get('header') or c.get('live_primary') or c.get('header') or '';pre,_=split_header(h)
 original=pre;pre='#EXTINF:-1'
 for k in ('tvg-logo','tvg-country','tvg-language','tvg-shift','radio','catchup','catchup-days'):
  v=attr(original,k)
  if v:pre=set_attr(pre,k,v)
 n=int(s['number'] if alt and s else c['number']);name=c['name']
 if alt:name+=' (alternativa '+str(alt)+')'
 if wait:name+=' — SIN SEÑAL'
 for k,v in [('group-title',c['group']),('tvg-id',c['id']),('tvg-name',c['name']),('tvg-chno',n)]:pre=set_attr(pre,k,v)
 pre=set_attr(pre,'tvg-logo',c.get('logo') or attr(original,'tvg-logo') or field(c.get('live_primary') or c.get('header',''),'tvg-logo') or '')
 return pre+','+str(n).zfill(3)+' - '+name

def flag_identity(d):
 byurl=defaultdict(list)
 for c in d['channels']:
  for s in c['signals']:
   if s.get('approved'):byurl[s['url']].append((c,s))
 for pairs in byurl.values():
  if len({(c['group'],norm(c['name'])) for c,s in pairs})>1:
   for c,s in pairs:s['identity_warning']='URL compartida por diferentes identidades; confirmar contenido localmente'
 return sum(bool(s.get('identity_warning')) for c in d['channels'] for s in c['signals'])

def render(d):
 out=['#EXTM3U'+(' x-tvg-url="'+BASE+'epg.xml"' if epg_text(d) else '')];used=set();counts=Counter();waits={};visible=set();stats=Counter();espn_counts=Counter();chosen={}
 # Rank ESPN across HD/SD names and groups, not per spelling. Cap globally.
 ep=defaultdict(list)
 for c in d['channels']:
  if c.get('excluded') or event(c['name'],c['group']):continue
  k=espn(c['name'])
  if k:
   for s in c['signals']:
    if viable(s,c['group']=='Paraguay') and (s.get('samsung')=='ok' or s.get('state')=='ok' or (s.get('published_before') and str(s.get('external_checker',{}).get('status','')).lower()=='online' and not s.get('known_bad_initial'))):ep[k].append((c,s))
 for k,items in ep.items():
  seen=set()
  for c,s in sorted(items,key=lambda x:rank(x[1]),reverse=True):
   if s['url'] in seen:continue
   seen.add(s['url']);chosen[(c['id'],s['url'])]=True
   if len(seen)>=d['config']['espn_limit']:break
 def emit(c,s=None,alt=False,wait=False):
  u=BASE+screen_path(c) if wait else s['url']
  if u in used:return False
  used.add(u);visible.add(c['id']);counts[c['group']]+=1
  h=render_header(c,s,alt,wait);out.append(h)
  # Existing player options can contain access credentials; do not emit arbitrary directives.
  out.append(u)
  if wait:waits[screen_path(c)]=c['name'];stats['waiting']+=1
  else:
   stats['published']+=1
   if s.get('samsung')=='ok' and not s.get('samsung_stale'):stats['samsung_ok']+=1
   elif s.get('state')=='ok':stats['checker_ok']+=1
   else:stats['legacy_or_grace']+=1
   if c['group']=='Paraguay':
    stats['py_signals']+=1
    if s.get('samsung')=='ok' and not s.get('samsung_stale'):stats['py_samsung_recent']+=1
    elif s.get('state')=='ok':stats['py_checker_only']+=1
    else:
     stats['py_grace']+=1
     if s.get('samsung_stale'):stats['py_historical_needs_device_test']+=1
    if s.get('samsung_stale'):stats['py_samsung_historical_published']+=1
   k=espn(c['name'])
   if k:espn_counts[k]+=1
  return True
 for g in d['group_order']:
  for c in sorted([x for x in d['channels'] if x['group']==g],key=lambda x:x['number']):
   if c.get('excluded') or event(c['name'],g):
    stats['events_excluded']+=max(1,len(c['signals'])+len(c.get('restricted_url_hashes',[])));continue
   k=espn(c['name']);valid=[s for s in c['signals'] if viable(s,g=='Paraguay') and (not k or (c['id'],s['url']) in chosen)]
   valid.sort(key=rank,reverse=True);i=0
   for s in valid:
    if emit(c,s,alt=i):i+=1
   if not i and g=='Paraguay':emit(c,wait=True)
 expected={c['id'] for c in d['channels'] if c['group']=='Paraguay' and not c.get('excluded') and not event(c['name'],c['group'])}
 if not expected<=visible:raise RuntimeError('Se perderían identidades paraguayas: '+str(expected-visible))
 if any(n>d['config']['espn_limit'] for n in espn_counts.values()):raise RuntimeError('Exceso ESPN')
 for k in ('events_excluded','published','waiting','py_signals','samsung_ok','checker_ok','legacy_or_grace','py_samsung_recent','py_checker_only','py_grace','py_samsung_historical_published','py_historical_needs_device_test'):stats.setdefault(k,0)
 stats['py_channels']=len(expected);stats['py_with_signal']=len(expected)-len(waits);stats['py_waiting']=len(waits);stats['visible_total']=sum(counts.values());stats['pending_approval']=sum(not s.get('approved') for c in d['channels'] for s in c['signals'] if not c.get('excluded'));stats['local_retest']=sum(bool(s.get('local_retest')) for c in d['channels'] for s in c['signals']);stats['espn_published']=sum(espn_counts.values())
 return '\n'.join(out)+'\n',counts,waits,stats

def append_log(d,events):
 old=LOG.exists() and LOG.stat().st_size>0
 if old:
  with LOG.open(encoding='utf-8-sig',newline='') as f:fields=next(csv.reader(f),[])
  if fields!=LOG_FIELDS:
   d['legacy_history_csv']=LOG.read_text(encoding='utf-8-sig');old=False
 with LOG.open('a' if old else 'w',encoding='utf-8',newline='') as f:
  w=csv.writer(f)
  if not old:w.writerow(LOG_FIELDS)
  for e in events:w.writerow([NOW(),*e])

def manifest(text,guide,waits):
 return hashlib.sha256(json.dumps({'m3u':text,'epg':guide,'waits':waits,'screen_version':1},ensure_ascii=False,sort_keys=True).encode()).hexdigest()
def prepare_site(text,guide,waits,site):
 site.mkdir(exist_ok=True);(site/'sin_senal').mkdir(exist_ok=True);atomic(site/'Paraguay.m3u',text)
 if guide:atomic(site/'epg.xml',guide)
 (site/'.nojekyll').touch()
 font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
 # Individual media paths, no reliance on query strings or external images.
 def generate(item):
  path,name=item;tmp=site/(path+'.txt');target=site/path
  tmp.write_text(name.replace('\n',' ').replace('\r',' ')[:120],encoding='utf-8')
  filt=f"drawtext=fontfile={font}:textfile={tmp.resolve()}:expansion=none:fontsize=23:fontcolor=white:x=(w-tw)/2:y=86,drawtext=fontfile={font}:text='SIN SEÑAL':fontsize=38:fontcolor=white:x=(w-tw)/2:y=138,drawtext=fontfile={font}:text='Mi-IPTV | Pendiente de recuperación':fontsize=16:fontcolor=0xa9c4e5:x=(w-tw)/2:y=205"
  try:subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-f','lavfi','-i','color=c=0x101827:s=640x360:r=10','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-vf',filt,'-t','8','-c:v','libx264','-threads','1','-preset','ultrafast','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',str(target)],check=True,timeout=35,capture_output=True)
  finally:tmp.unlink(missing_ok=True)
 with ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(generate,waits.items()))
 atomic(site/'version.txt',manifest(text,guide,waits)+'\n')

# Candidate review through Catalogo.json: explicit accepted identity and approval only.
def approve_candidates(d):
 idx=index_channels(d)
 for candidate in d.get('new_channel_candidates',{}).values():
  if candidate.get('accepted') is not True:continue
  c=channel(d,'Paraguay',candidate['name'],idx,cid=candidate.get('id',''))
  if candidate.get('id') and candidate['id'] not in c.setdefault('external_ids',[]):c['external_ids'].append(candidate['id'])
  for u in candidate.get('urls',[]):signal(c,u,source=candidate['source'])
  candidate['status']='identidad incorporada; enlaces por revisar'

def review_artifacts(d,folder):
 folder.mkdir(parents=True,exist_ok=True);test=['#EXTM3U'];used=set();report=[];local=[]
 for c in d['channels']:
  for s in c['signals']:
   if c.get('excluded'):continue
   state=s.get('state','pending');sam=s.get('samsung','');approved=bool(s.get('approved'));check=s.get('last_check','')
   if not approved or state!='ok' or s.get('local_retest') or sam in ('failed','audio_only'):
    report.append([c['id'],c['number'],s.get('number',''),digest(s['url']),c['name'],c['group'],state,sam,approved,check,s.get('failures',0),s.get('source',''),s.get('media',{}).get('reason',''),s.get('local_retest',False)])
   if c['group']=='Paraguay' and approved and not s.get('revoked') and not s.get('identity_hold') and safe_url(s['url']) and sam!='identity_pending' and s['url'] not in used and ((state=='ok' and sam in ('failed','audio_only')) or s.get('local_retest')):
    used.add(s['url']);local.append((c,s))
 with (folder/'Revision.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['id','numero_canal','numero_senal','huella_url','canal','grupo','checker','samsung','aprobado','ultima_prueba','fallos','fuente','detalle','repetir_local']);w.writerows(report)
 priority={'PY-092':0,'PY-017':1,'PY-107':2}
 local.sort(key=lambda cs:(priority.get(cs[0]['id'],3),cs[1].get('state')!='ok',cs[0]['number'],cs[1]['number']))
 with (folder/'Prueba_Samsung.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['numero','canal','url','estado_samsung','fecha'])
  for c,s in local:
   h=render_header(c,s,alt=1);test.extend([h,s['url']]);w.writerow([s['number'],c['name'],s['url'],'',''])
 if len(test)>1:atomic(folder/'Prueba_Samsung.m3u','\n'.join(test)+'\n')
 atomic(folder/'Fuentes.json',json.dumps({'sources':d.get('sources',[]),'source_stats':d.get('source_stats',{}),'historical_import':d.get('historical_import',[]),'restricted':d.get('import_flags',{})},ensure_ascii=False,indent=2)+'\n')

def prune_log():
 if not LOG.exists():return
 cutoff=dt.datetime.now(dt.timezone.utc)-dt.timedelta(days=30)
 with LOG.open(encoding='utf-8-sig',newline='') as f:reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
 if fields!=LOG_FIELDS:return
 tmp=LOG.with_suffix('.tmp')
 with tmp.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
  for r in rows:
   try:date=dt.datetime.fromisoformat(r['fecha'].replace('Z','+00:00')); date=date if date.tzinfo else date.replace(tzinfo=dt.timezone.utc)
   except (TypeError,ValueError):w.writerow(r);continue
   if date>=cutoff:w.writerow(r)
 tmp.replace(LOG)

def main():
 p=argparse.ArgumentParser();p.add_argument('mode',choices=['preview','activate','maintain','cleanup','site']);p.add_argument('--offline',action='store_true');p.add_argument('--refresh-preview',action='store_true');p.add_argument('--browser',action='store_true');p.add_argument('--confirm-cleanup',action='store_true');p.add_argument('--allow-mass-drop',action='store_true');a=p.parse_args()
 d=json.loads(DB.read_text(encoding='utf-8-sig'));events=[];initial=not d.get('active');checked=recovered=new=browsed=0;checked_groups=Counter()
 if a.mode=='maintain' and (initial or d.get('publication_paused')):print('Migración no activada o publicación en pausa.');return
 if a.mode=='cleanup':
  if not a.confirm_cleanup or not d.get('active') or d.get('publication_paused') or not M3U.exists() or not d.get('migrated'):raise RuntimeError('Confirmar prueba real y respaldo antes de limpiar.')
  for f in LEGACY:
   q=ROOT/f
   if q.is_file():q.unlink()
  print('Archivos antiguos eliminados. Los YAML anteriores se eliminan manualmente.');return
 if a.mode=='site':
  text,counts,waits,stats=render(d);guide=epg_text(d)
  if M3U.read_text(encoding='utf-8')!=text:raise RuntimeError('Catálogo y M3U no coinciden')
  prepare_site(text,guide,waits,ROOT/'_site');return
 if initial or a.mode=='preview':
  if not d.get('active'):migrate(d)
 # Persist old identity set for integrity; never remove channels in maintenance.
 py_before={c['id'] for c in d['channels'] if c['group']=='Paraguay'}
 groups_before=tuple(d['group_order']);numbers(d);approve_candidates(d);numbers(d)
 consumed=[]
 if a.mode!='preview':consumed=import_reports(d,events)
 refresh_samsung(d)
 if not a.offline and (a.mode!='preview' or a.refresh_preview):
  now=int(time.time());cfg=d['config']
  if a.refresh_preview or now-d.get('last_discovery',0)>=3600*cfg['discovery_hours']:new=discover(d,events)
  if now-d.get('last_metadata',0)>=3600*cfg['metadata_hours']:metadata(d,events);epg(d,events)
  numbers(d);checked,recovered,bc,checked_groups=check(d,events)
  if a.browser:
   browsed=browser_check(bc,events,cfg['browser_batch']);d['last_browser']=int(time.time())
 if not py_before<={c['id'] for c in d['channels'] if c['group']=='Paraguay'} or tuple(d['group_order'])!=groups_before:raise RuntimeError('Cambio inesperado de identidades/grupos')
 refresh_samsung(d)
 identity_flags=flag_identity(d)
 text,counts,waits,stats=render(d);guide=epg_text(d);version=manifest(text,guide,waits)
 # No event entries or duplicate actual URLs in output, and every display number unique.
 rr=list(parse(text));assert len(rr)==len({r['url'] for r in rr});assert len(rr)==len({header_number(r['header']) for r in rr});assert all(not event(r['name'],r['group']) for r in rr)
 if set(counts)-set(d['group_order']):raise RuntimeError('Grupo inesperado')
 old_count=len(read_m3u(M3U));drop=1-len(rr)/max(old_count,1)
 report={'checked':checked,'checked_py':checked_groups['Paraguay'],'checked_international':checked_groups['Internacional'],'recovered':recovered,'new_candidates':new,'browser_tests':browsed,**dict(stats),'groups_configured':len(d['group_order']),'groups_visible':len(counts),'groups_empty':[g for g in d['group_order'] if not counts[g]],'groups':dict(counts),'previous_total':old_count,'drop_fraction':round(drop,3),'number_conflicts':len(d.get('number_conflicts',[])),'identity_flags':identity_flags,'epg_programmes':sum(x.get('programmes',0) for x in d.get('metadata',{}).get('epg_sources',[])),'version':version}
 print(json.dumps(report,ensure_ascii=False,indent=2))
 review_artifacts(d,ROOT/'_review')
 if a.mode=='preview':
  q=ROOT/'_preview';q.mkdir(exist_ok=True);atomic(q/'Paraguay.m3u',text);atomic(q/'Resumen.json',json.dumps(report,ensure_ascii=False,indent=2)+'\n');atomic(q/'Catalogo.json',json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n');return
 if not initial and drop>d['config']['mass_drop_fraction'] and not a.allow_mass_drop:raise RuntimeError('Reducción masiva; no se guardan cambios. Revisar y aprobar manualmente.')
 d['active']=True;d['publication_paused']=False;d['publication_version']=version;d['last_summary']=report;append_log(d,events);prune_log();atomic(DB,json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n');atomic(M3U,text)
 for p in consumed:p.unlink()
if __name__=='__main__':main()
