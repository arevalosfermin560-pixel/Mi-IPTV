"""Ficha nacional reproducible desde el catálogo y la lista realmente publicada."""
import datetime as dt
from collections import Counter, defaultdict
from urllib.parse import urlsplit
import Motor_IPTV as m

CRITICAL = {'PY-092','PY-017','PY-016','PY-107','PY-043','PY-088','PY-094','PY-101','PY-037','PY-058','PY-004','PY-065','PY-062','PY-020','PY-NUEVO-2068'}

def safe(value):
    # GitHub Markdown: plain text only; untrusted source metadata must not create
    # HTML, links, headings or tables. Never include secret or raw candidate URLs.
    t = str(value if value is not None else '').replace('\r',' ').replace('\n',' ')
    return m.html.escape(t, quote=True).replace('|','&#124;').replace('[','&#91;').replace(']','&#93;').replace('!','&#33;').replace('`','&#96;')[:400]

def host(url):
    try: return urlsplit(str(url)).hostname or ''
    except ValueError: return ''

def source_ref(url):
    try:
        p = urlsplit(str(url))
        # Only public reference addresses without credentials, queries or fragments.
        if m.safe_url(url) and not p.query and not p.fragment and not p.path.lower().endswith(('.m3u8','.mpd','.ts','.mp4')):
            return safe(url)
    except (ValueError,TypeError): pass
    return safe(host(url) or 'referencia histórica')

def record_daily(signal, state, today=None):
    today = today or dt.datetime.now(dt.timezone.utc).date()
    key = today.isoformat()
    stats = signal.setdefault('quality_days', {})
    bucket = stats.setdefault(key, {'ok':0,'failed':0,'suspect':0})
    bucket[state if state in bucket else 'failed'] += 1
    cutoff = (today-dt.timedelta(days=29)).isoformat()
    for day in list(stats):
        if not cutoff <= day <= key: stats.pop(day,None)

def health(signal, today=None):
    today = today or dt.datetime.now(dt.timezone.utc).date()
    cutoff = (today-dt.timedelta(days=13)).isoformat()
    days = [v for k,v in signal.get('quality_days',{}).items() if cutoff<=k<=today.isoformat()]
    samples=sum(sum(int(x) for x in v.values()) for v in days)
    ok=sum(int(v.get('ok',0)) for v in days)
    return f'{round(100*ok/samples)}% ({ok}/{samples})' if len(days)>=2 and samples>=3 else f'Sin datos suficientes ({samples} pruebas; {len(days)} días)'

def reason(s):
    detail=s.get('media') or {}
    return detail.get('reason') or ('Muestra multimedia completada' if s.get('state')=='ok' else 'Sin diagnóstico registrado')

def next_action(c,live):
    ss=c.get('signals',[])
    if c.get('classification_hold')=='foreign_broadcast_only':return 'Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional.'
    if any(s.get('samsung')=='ok' and not s.get('samsung_stale') and s['url'] in live for s in ss):
        return 'Conservar señal confirmada en Samsung.'
    if any(s.get('state')=='ok' and s.get('approved') and s.get('local_retest') for s in ss):
        return 'Prueba Samsung de la alternativa que superó el checker.'
    if any(s.get('state')=='ok' and s.get('approved') and s.get('consecutive_ok',0)<2 and not s.get('published_before') for s in ss):
        return 'Completar segunda prueba multimedia antes de publicar.'
    if live:
        return 'Validar en Samsung; mantener el historial y la señal publicada.'
    if any(not s.get('approved') and not s.get('revoked') for s in ss):
        return 'Verificar procedencia oficial de los candidatos; después comprobar multimedia.'
    if not ss:
        return 'Localizar una página oficial o un proveedor autorizado con HLS público.'
    if any((s.get('media') or {}).get('http_status')==403 for s in ss):
        return 'Consultar la distribución oficial; no eludir restricciones de acceso.'
    return 'Buscar una nueva señal oficial y volver a comprobar; conservar identidad.'

def render(catalog,playlist,cfg,generated):
    entries=defaultdict(list)
    for r in m.parse(playlist):
        entries[r['tvg_id']].append(r)
    pages=defaultdict(list)
    for p in cfg.get('official_pages',[]): pages[p['id']].append(p)
    stats=catalog.get('source_stats',{})
    cs=sorted(catalog['channels'],key=lambda c:(c['id'] not in CRITICAL,c['number']))
    live_count=0; pending=0; zero=0; confirmed=0; checked_only=0; historic=0; held=0; reasons=Counter()
    sections=[]
    for c in cs:
        rs=entries[c['id']]
        live={r['url'] for r in rs if not m.placeholder(r['url'])}
        ss=c.get('signals',[])
        fresh=any(s['url'] in live and s.get('samsung')=='ok' and not s.get('samsung_stale') for s in ss)
        checker=any(s['url'] in live and s.get('state')=='ok' for s in ss)
        foreign=c.get('classification_hold')=='foreign_broadcast_only'
        held+=foreign
        if not foreign:
            live_count+=bool(live);pending+=not bool(live);zero+=not bool(ss)
            confirmed+=fresh;checked_only+=bool(live) and not fresh and checker
            historic+=bool(live) and not fresh and not checker
        state=('Registro extranjero en revisión; no publicado' if foreign else 'Confirmado en Samsung' if fresh else 'Muestra técnica OK; Samsung pendiente' if checker else 'Señal histórica/en gracia publicada' if live else 'SIN SEÑAL')
        lines=[f"### {c['number']:03d} — {safe(c['name'])}",f"- Identidad permanente: {safe(c['id'])}. Estado: **{state}**.",f"- Alternativas registradas: {len(ss)}; visibles con URL real: {len(live)}.",f"- Próximo paso: {next_action(c,live)}."]
        known={}
        for p in pages[c['id']]: known[p['url']]=p
        for p in c.get('sources',[]):
            if p.get('url'): known.setdefault(p['url'],p)
        for s in ss:
            for u in [s.get('source'),*s.get('source_urls',[])]:
                if host(u):known.setdefault(u,{'type':'catalog_reference'})
        if known:
            lines+=['','**Fuentes y referencias:**']
            for u,p in sorted(known.items()):
                st=stats.get(u,{})
                more=[]
                if st.get('last_attempt'):more.append('última consulta '+safe(st['last_attempt']))
                if st.get('errors'):more.append('error '+safe(st.get('last_error','')))
                elif 'last_found' in st:more.append(f"{st['last_found']} HLS directos")
                if st.get('embed_hosts'):more.append('reproductor externo: '+safe(', '.join(st['embed_hosts'])))
                if p.get('note'):more.append(safe(p['note']))
                lines.append(f"- {source_ref(u)} — {safe(p.get('type',p.get('kind','referencia')))}"+(' · '+'; '.join(more) if more else ''))
        else:lines+=['- Fuente oficial: sin localizar.']
        if ss:
            lines+=['','| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |','|---:|---|---|---|---|---|---|---|']
            for s in sorted(ss,key=lambda a:a.get('number',0)):
                md=s.get('media') or {}
                sam=s.get('samsung') or 'sin prueba'
                if sam=='ok' and s.get('samsung_stale'):sam='ok histórico; repetir'
                tech=s.get('state','pending')
                if not s.get('approved'):tech+=' / por aprobar'
                if s.get('state')!='ok': reasons[reason(s)]+=1
                q=' / '.join(str(x) for x in (md.get('video_codec'),md.get('audio_codec'),f"{md['height']}p" if md.get('height') else '',f"{md['sample_seconds']} s" if md.get('sample_seconds') else '') if x)
                diag=reason(s)+(f"; {q}" if q else '')
                lines.append('| '+' | '.join(safe(x) for x in (s.get('number',''),f"{host(s['url'])} / {m.digest(s['url'])}",tech,sam,'sí' if s['url'] in live else 'no',s.get('last_check') or 'sin prueba',diag,health(s)))+' |')
        else:lines+=['- Sin ninguna URL registrada.']
        sections.append('\n'.join(lines))
    intro=['# Fichas técnicas permanentes — Paraguay','',f'Actualizado: {safe(generated)} (UTC). Generado automáticamente a partir del catálogo persistente y del M3U nacional.','',f'- Identidades totales preservadas: **{len(cs)}**; nacionales: **{len(cs)-held}**; con URL publicada: **{live_count}**; sin señal: **{pending}**. Registros extranjeros sin señal (no cuentan como nacionales): **{held}**.','- '+f'Samsung reciente: **{confirmed}**; muestra técnica OK sin confirmación reciente: **{checked_only}**; histórico/en gracia publicado: **{historic}**.',f'- Canales sin una URL registrada: **{zero}**. Los canales en espera siguen visibles con su mismo número.','- El porcentaje de salud corresponde a las comprobaciones registradas desde esta mejora en los últimos 14 días; requiere tres muestras en dos fechas. No mide reproducción real en Samsung.','- No se muestran URLs de candidatos ni credenciales; el catálogo interno conserva el enlace exacto.','', '## Diagnósticos de las señales no OK','']
    intro.extend(f'- {safe(k)}: {v}' for k,v in reasons.most_common())
    intro+=['','## Canales (prioritarios primero, después por número permanente)','']
    return '\n'.join(intro+sections)+'\n'

def write(path,catalog,playlist,cfg,generated):
    m.atomic(path,render(catalog,playlist,cfg,generated))
