# Fichas técnicas permanentes — Paraguay

Actualizado: 2027-01-01T12:47:15+00:00 (UTC). Generado automáticamente a partir del catálogo persistente y del M3U nacional.

- Identidades totales preservadas: **207**; nacionales: **168**; con URL publicada: **51**; sin señal: **117**. Registros extranjeros sin señal (no cuentan como nacionales): **39**.
- Samsung reciente: **0**; muestra técnica OK sin confirmación reciente: **31**; histórico/en gracia publicado: **20**.
- Canales sin una URL registrada: **80**. Los canales en espera siguen visibles con su mismo número.
- El porcentaje de salud corresponde a las comprobaciones registradas desde esta mejora en los últimos 14 días; requiere tres muestras en dos fechas. No mide reproducción real en Samsung.
- No se muestran URLs de candidatos ni credenciales; el catálogo interno conserva el enlace exacto.

## Diagnósticos de las señales no OK

- Sin diagnóstico registrado: 55
- servidor no accesible: 20
- DNS no resolvió: 17
- sin pista de video o audio: 16
- HTTP 404: 11
- ffprobe sin acceso o sin decodificación: 10
- muestra predominantemente negra, congelada o silenciosa; requiere revisión: 4
- HTTP 403: 2

## Canales (prioritarios primero, después por número permanente)

### 004 — ABC TV
- Identidad permanente: PY-004. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 4; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- raw.githubusercontent.com — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- teleonline.github.io — catalog_reference
- https://www.abc.com.py/tv/ — official · última consulta 2027-01-01T12:43:09+00:00; 0 HLS directos; ABC TV: sección En Vivo

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 5 | cdn.jwplayer.com / 1cbd0c3b014f4b30 | failed | failed | no | 2027-01-01T12:43:22+00:00 | HTTP 404 | 0% (0/30) |
| 6 | d2e809bgs49c6y.cloudfront.net / e76988494ce0765f | failed | failed | no | 2027-01-01T12:43:22+00:00 | DNS no resolvió | 0% (0/30) |
| 2317 | 45.184.109.10 / 1e393aff1857365c | failed | ok histórico; repetir | sí | 2027-01-01T12:43:50+00:00 | ffprobe sin acceso o sin decodificación | 0% (0/108) |
| 27539 | www.youtube.com / 177e75641e3126dc | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 020 — Canal 8 C&amp;C Producciones
- Identidad permanente: PY-016. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2328 | video.hostingcaaguazu.com / ee15b97f99e2783d | ok | failed | no | 2027-01-01T12:43:42+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 43% (40/92) |
### 021 — Canal 8 Visión TV
- Identidad permanente: PY-017. Estado: **SIN SEÑAL**.
- Alternativas registradas: 2; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- play.google.com — reference · Ficha de aplicación oficial de Visión TV Villarrica; no es una señal IPTV.
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www-visioncomunicaciones-com-py.filesusr.com/html/ebec6a_3235b5f949fc43847660ebb96356bfab.html — reference · última consulta 2026-12-23T15:51:15+00:00; 1 HLS directos; Reproductor embebido de video Vision TV en el sitio oficial (no el reproductor Vision FM). Fallo de reproducción observado 22/12/2026; solo HLS público, sin tokens. Reproductor anterior; el sitio oficial enlaza un iframe diferente en la revisión del 23/12/2026.
- https://www-visioncomunicaciones-com-py.filesusr.com/html/ebec6a_4e85ee1d147beb22b237824c0c9c222c.html — official · última consulta 2027-01-01T12:42:05+00:00; 1 HLS directos; Reproductor de video Vision TV enlazado en visioncomunicaciones.com.py el 23/12/2026. Se observó pantalla de sesión expirada aun recargando; no es prueba de emisión utilizable. Solo comprobar HLS público tal como se declara y exigir muestras multimedia completas.
- https://www.visioncomunicaciones.com.py/ — reference · Visión Comunicaciones Villarrica: sitio oficial con sección EN VIVO y reproductor Vision TV; el reproductor informó Unable to play media el 22/12/2026 23:22 PY.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2329 | tigocloudgen.desdeparaguay.net / d922f34daae1fbfe | failed | failed | no | 2027-01-01T12:43:22+00:00 | DNS no resolvió | 0% (0/30) |
| 29042 | tigocloudgen.desdeparaguay.net / e275cbdcb3ffdc9b | failed | sin prueba | no | 2027-01-01T12:43:20+00:00 | DNS no resolvió | 0% (0/75) |
### 023 — Canal Pro
- Identidad permanente: PY-020. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.canalpro.com.py/ — reference · Registro público de metadatos iptv-org/database (CanalPro.py, identificador exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://www.canalpro.com.py/en-vivo — official · última consulta 2027-01-01T12:43:11+00:00; 0 HLS directos; Canal Pro: señal en vivo

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2331 | www.desde-paraguay.com / 1494500821ad9e5f | ok | ok histórico; repetir | sí | 2027-01-01T12:43:42+00:00 | Muestra multimedia completada; h264 / aac / 1080p / 15.0 s | 100% (108/108) |
### 044 — Latele
- Identidad permanente: PY-043. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 3; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://latele.com.py/ — reference · Registro público de metadatos iptv-org/database (Latele.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.desdepylabs.com/External/tvaccion/latele — official · última consulta 2027-01-01T12:42:55+00:00; 0 HLS directos; Reproductor enlazado desde la página en vivo de Latele. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://www.latele.com.py/en-vivo — official · última consulta 2027-01-01T12:43:09+00:00; 0 HLS directos; reproductor externo: www.desdepylabs.com; Latele: página de señal en vivo

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2348 | copacotf.desdeparaguay.net / d023e9d329e3d148 | failed | ok histórico; repetir | sí | 2027-01-01T12:43:22+00:00 | sin pista de video o audio; h264 / 720p | 0% (0/32) |
| 4172 | copacotf.desdeparaguay.net / af9a93d34a55e50f | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
| 4231 | 190.128.214.97 / 4c4e242e9fab62e4 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 060 — NPY
- Identidad permanente: PY-058. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 2; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://npy.com.py/en-vivo/ — official · última consulta 2027-01-01T12:43:10+00:00; 0 HLS directos; reproductor externo: www.desdepylabs.com; NPY: señal anunciada por NPY oficial
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.desdepylabs.com/External/tvaccion/npy — official · última consulta 2027-01-01T12:42:57+00:00; 0 HLS directos; Reproductor enlazado desde NPY en vivo. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 61 | rds3tf.desdeparaguay.net / f1653f0ffa7bc887 | failed | ok histórico; repetir | sí | 2027-01-01T12:43:26+00:00 | sin pista de video o audio; h264 / 720p | 0% (0/87) |
| 2359 | copacogen.desdeparaguay.net / 26d19f0bba5c3237 | failed | failed | no | 2027-01-01T12:43:24+00:00 | sin pista de video o audio; h264 / 720p | 0% (0/30) |
### 067 — Paraguay TV
- Identidad permanente: PY-062. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.paraguaytv.gov.py/ — official · última consulta 2027-01-01T12:43:11+00:00; 0 HLS directos; Emisora estatal: permite únicamente su dominio oficial y el host de streaming ya registrado.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2365 | stream.paraguaytv.gov.py / 7c7a245a8ac6d9e0 | ok | ok histórico; repetir | sí | 2027-01-01T12:43:50+00:00 | Muestra multimedia completada; h264 / aac / 1080p / 15.0 s | 92% (99/108) |
### 068 — Paravisión
- Identidad permanente: PY-065. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 2; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- http://www.paravision.com.py/ — reference · Registro público de metadatos iptv-org/database (Paravision.py, identificador exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.paravision.com.py/ — official · última consulta 2027-01-01T12:43:13+00:00; 0 HLS directos; Sitio oficial con reproductor; solo enlace HLS abierto expresamente publicado.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 69 | 45.184.109.10 / f8e3ca1f96560aac | failed | ok histórico; repetir | sí | 2027-01-01T12:43:24+00:00 | ffprobe sin acceso o sin decodificación | 0% (0/31) |
| 2366 | 45.170.130.224 / 16e551d3fef99d53 | ok | audio_only | no | 2027-01-01T12:43:50+00:00 | Muestra multimedia completada; mpeg2video / mp2 / 480p / 15.0 s | 99% (107/108) |
### 087 — SNT
- Identidad permanente: PY-088. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 6; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.snt.com.py/ — reference · Registro público de metadatos iptv-org/database (SNT.py, identificador exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://www.snt.com.py/envivo/ — official · última consulta 2027-01-01T12:43:17+00:00; 0 HLS directos; SNT: página de señal en vivo

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 88 | alba-py-snt-snt.stream.mediatiquestream.com / 4237aa65903bac2d | failed | failed | no | 2027-01-01T12:43:24+00:00 | DNS no resolvió | 0% (0/28) |
| 89 | alba-py-snt-snt.stream.mediatiquestream.com / c8c2b87791c0b46d | failed | failed | no | 2027-01-01T12:43:20+00:00 | DNS no resolvió | 0% (0/25) |
| 90 | d3epa8orr2qy3m.cloudfront.net / f052b0786501e5a7 | failed | failed | no | 2027-01-01T12:43:22+00:00 | DNS no resolvió | 0% (0/30) |
| 91 | deh05ueq91v6s.cloudfront.net / 4972d75bfb01ca30 | failed | failed | no | 2027-01-01T12:43:24+00:00 | DNS no resolvió | 0% (0/30) |
| 2382 | 45.184.109.10 / 40ad6750fee554ac | failed | ok histórico; repetir | sí | 2027-01-01T12:43:56+00:00 | ffprobe sin acceso o sin decodificación | 0% (0/108) |
| 4235 | tv.mitvparaguay.com / 42672fa9eea91f7f | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 097 — Telefuturo
- Identidad permanente: PY-092. Estado: **SIN SEÑAL**.
- Alternativas registradas: 5; visibles con URL real: 0.
- Próximo paso: Verificar procedencia oficial de los candidatos; después comprobar multimedia..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- play.google.com — reference · Aplicación oficial de Grupo Vierci con transmisión en vivo declarada. Referencia de soporte; no extraer sesiones ni asumir M3U.
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://telefuturo.com.py/ — reference · Registro público de metadatos iptv-org/database (Telefuturo.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://www.desdepylabs.com/External/tvaccion/telefuturo — official · última consulta 2027-01-01T12:42:06+00:00; 0 HLS directos; Reproductor HTML5 enlazado directamente por Telefuturo oficial; imagen en vivo observada 22/12/2026 23:21 PY. Solo HLS público sin tokens; no confirma compatibilidad Samsung. Revisión 23/12/2026: el reproductor mostró error de listas de reproducción; las variantes con vencimiento no son HLS permanentes.
- https://www.telefuturo.com.py/envivo — official · última consulta 2027-01-01T12:42:06+00:00; 0 HLS directos; reproductor externo: www.desdepylabs.com; Telefuturo: página de señal en vivo

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 98 | copacotf.desdeparaguay.net / def2d6c63029e3f9 | failed | failed | no | 2027-01-01T12:43:28+00:00 | sin pista de video o audio; h264 / 720p | 0% (0/52) |
| 99 | copacotf.desdeparaguay.net / 49e4f8d32db8ca19 | failed | failed | no | 2027-01-01T12:43:25+00:00 | sin pista de video o audio; h264 / 720p | 0% (0/79) |
| 2386 | copacogen.desdeparaguay.net / 8b7033d56159e523 | failed | failed | no | 2027-01-01T12:43:22+00:00 | sin pista de video o audio; h264 / 720p | 0% (0/84) |
| 4173 | copacogen.desdeparaguay.net / 534cdda8b745191c | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
| 25632 | 158.172.217.18 / 57440eafa93df762 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 100 — Trece
- Identidad permanente: PY-094. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 4; visibles con URL real: 2.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- http://www.trece.com.py/ — reference · Registro público de metadatos iptv-org/database (Trece.py, nombre exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- teleonline.github.io — catalog_reference
- https://trece.com.py/vivo — official · última consulta 2027-01-01T12:43:17+00:00; error HTTPError; Dirección anunciada por el propio canal, variante sin www.
- https://www.trece.com.py/vivo — official · última consulta 2027-01-01T12:43:18+00:00; error HTTPError; Trece: enlace de emisión anunciado por el canal

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 101 | rds3gen.desdeparaguay.net / 1022657839425dda | failed | sin prueba | no | 2027-01-01T12:43:28+00:00 | sin pista de video o audio; h264 / 720p | 0% (0/108) |
| 102 | streaming.trece.com.py / dc6ea802be6780e7 | failed | failed | no | 2027-01-01T12:43:28+00:00 | ffprobe sin acceso o sin decodificación | 0% (0/108) |
| 103 | tv.mitvparaguay.com / 04ae75f97ee21f7e | failed | ok histórico; repetir | sí | 2027-01-01T12:43:28+00:00 | sin pista de video o audio | 0% (0/108) |
| 2387 | 45.184.109.10 / 0cfef841e039096c | failed | ok histórico; repetir | sí | 2027-01-01T12:43:28+00:00 | ffprobe sin acceso o sin decodificación | 0% (0/107) |
### 111 — Unicanal
- Identidad permanente: PY-101. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 6; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- http://www.unicanal.com.py/ — reference · Registro público de metadatos iptv-org/database (Unicanal.py, identificador exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- raw.githubusercontent.com — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- teleonline.github.io — catalog_reference
- https://unicanal.com.py/vivo/ — official · última consulta 2027-01-01T12:43:18+00:00; error HTTPError; Dirección anunciada por el propio canal, variante sin www.
- https://www.unicanal.com.py/vivo/ — official · última consulta 2027-01-01T12:43:18+00:00; error HTTPError; Unicanal: enlace de emisión anunciado por el canal

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 112 | 45.55.127.106 / 64318e5347bdc9ad | failed | failed | no | 2027-01-01T12:43:28+00:00 | ffprobe sin acceso o sin decodificación | 0% (0/108) |
| 113 | strm.unicanal.com.py / 9437dbf03e3b5368 | failed | failed | no | 2027-01-01T12:43:24+00:00 | DNS no resolvió | 0% (0/27) |
| 114 | strm.unicanal.com.py / 741725a5938c2332 | failed | failed | no | 2027-01-01T12:43:20+00:00 | DNS no resolvió | 0% (0/26) |
| 115 | rds3gen.desdeparaguay.net / 0e37b01b714c1bd3 | failed | failed | no | 2027-01-01T12:43:31+00:00 | sin pista de video o audio; h264 / 720p | 0% (0/108) |
| 2394 | 45.184.109.10 / 59475aeb6e18e3f9 | failed | ok histórico; repetir | sí | 2027-01-01T12:43:51+00:00 | ffprobe sin acceso o sin decodificación | 0% (0/108) |
| 27538 | www.youtube.com / 567444d29d895133 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 120 — Visión Villarrica
- Identidad permanente: PY-107. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- play.google.com — reference · Aplicación oficial Canal 8 Visión TV de Villarrica. Referencia de soporte; no extraer sesiones ni asumir un enlace IPTV.
- https://www-visioncomunicaciones-com-py.filesusr.com/html/ebec6a_4e85ee1d147beb22b237824c0c9c222c.html — reference · última consulta 2027-01-01T12:42:05+00:00; 1 HLS directos; Referencia al reproductor oficial actual de Visión TV. El mismo reproductor corresponde al registro PY-017; no autoaprobar ni duplicar una URL en la lista. El video mostrado indicaba sesión expirada el 23/12/2026.
- https://www.visioncomunicaciones.com.py/ — reference · No fusionar automáticamente con otra identidad. El sitio de Visión Comunicaciones identifica Visión TV como Canal 39.1 digital y Canal 8; conservar el número 120 y no duplicar una URL en la publicación.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2399 | inliveserver.com / 53a7d1de1bbf3eea | failed | failed | no | 2027-01-01T12:43:30+00:00 | servidor no accesible | 0% (0/91) |
### 2217 — GEN
- Identidad permanente: PY-037. Estado: **SIN SEÑAL**.
- Alternativas registradas: 2; visibles con URL real: 0.
- Próximo paso: Verificar procedencia oficial de los candidatos; después comprobar multimedia..

**Fuentes y referencias:**
- https://gentv.desdepylabs.com/External/gentv — official · última consulta 2027-01-01T12:42:05+00:00; error HTTPError; Reproductor de GEN enlazado desde gen.com.py; no accesible durante la revisión. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.gen.com.py/ — official · última consulta 2027-01-01T12:42:06+00:00; 0 HLS directos; reproductor externo: gentv.desdepylabs.com; Página de GEN enlaza su reproductor específico. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://www.gen.com.py/senales/ — reference · GEN: información oficial de distribución
- https://www.youtube.com/@SomosGEN — reference · Canal oficial de YouTube; no extraer HLS temporal

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 4175 | rds3gen.desdeparaguay.net / 39e947c3e25c16b8 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
| 4237 | tv.mitvparaguay.com / be1c669e127269ea | failed | sin prueba | no | 2027-01-01T12:43:24+00:00 | ffprobe sin acceso o sin decodificación | 0% (0/108) |
### 2245 — Red Guaraní
- Identidad permanente: PY-NUEVO-2068. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://ayuda.tigo.com.py/hc/centro-de-ayuda/articles/2231174965730411-cual-es-la-grilla-de-canales-del-plan-tigo-on_etv-lite — reference
- https://www.redguarani.com.py/envivo — reference · Página histórica; no prueba de transmisión actual
- Sin ninguna URL registrada.
### 001 — 4DmásNoticias TV
- Identidad permanente: PY-001. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- https://4dmasnoticias.com.py/ — official · última consulta 2027-01-01T12:42:08+00:00; 0 HLS directos; Sitio del canal con señal en vivo identificada. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- www.desdepylabs.com — official · última consulta 2027-01-01T12:42:08+00:00; 0 HLS directos; Reproductor de 4D Más Noticias enlazado expresamente en su sitio oficial. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2314 | rds3.desdeparaguay.net / 4262b57320c55bca | failed | failed | no | 2027-01-01T12:43:50+00:00 | servidor no accesible | 3% (1/31) |
### 002 — 5 Días TV
- Identidad permanente: PY-002. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://5dias.com.py/ — reference · Registro público de metadatos iptv-org/database (5DiasTV.py, identificador exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://5dias.com.py/5d-tv — reference · Sección 5D TV de 5 Días; incluye videos, no demuestra un stream lineal. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2315 | 45.184.109.10 / 314d3675e6113e00 | failed | ok histórico; repetir | sí | 2027-01-01T12:44:50+00:00 | ffprobe sin acceso o sin decodificación | 0% (0/88) |
### 003 — A24 Paraguay
- Identidad permanente: PY-003. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://a24.com.py/en-vivo/ — official · última consulta 2027-01-01T12:43:14+00:00; 0 HLS directos; A24 Paraguay: reproductor público (Dailymotion puede no ofrecer M3U)
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://www.a24.com.py/ — reference · Registro público de metadatos iptv-org/database (A24Paraguay.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2316 | a24-live.argosworkspace.com / 547980b9c8e880e7 | ok | ok histórico; repetir | sí | 2027-01-01T12:44:42+00:00 | Muestra multimedia completada; h264 / aac / 1080p / 15.0 s | 89% (96/108) |
### 007 — AGR FM TV
- Identidad permanente: PY-005. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.agrfmtv.com.py/ — reference · Registro público de metadatos iptv-org/database (AGRFMTV.py, identificador exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2318 | tigocloud.desdeparaguay.net / 570cf086d5ddb274 | ok | ok histórico; repetir | sí | 2027-01-01T12:44:41+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 82% (75/92) |
### 008 — Alcance FM PLAY TV
- Identidad permanente: PY-006. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.alcance.com.py/ — reference · Registro público de metadatos iptv-org/database (AlcanceFMPLAYTV.py, identificador exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2319 | video.wilohosting.com / 645059c81ea546a7 | ok | failed | no | 2027-01-01T12:45:21+00:00 | Muestra multimedia completada; h264 / aac / 1080p / 15.0 s | 86% (93/108) |
### 009 — Almaya TV
- Identidad permanente: PY-110. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://almaya.com.py/ — reference · Registro público de metadatos iptv-org/database (AlmayaTV.py, nombre exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://tvonline.com.py/tv/almayatv.html — provider · última consulta 2027-01-01T12:43:19+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2320 | video.hostingcaaguazu.com / 21ba1d07cc0bb8a5 | suspect | ok histórico; repetir | sí | 2027-01-01T12:45:53+00:00 | muestra predominantemente negra, congelada o silenciosa; requiere revisión; h264 / aac / 720p / 15.0 s | 79% (81/102) |
### 010 — Alt Media TV
- Identidad permanente: PY-007. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://alt.com.py/ — reference · Registro público de metadatos iptv-org/database (AltMediaTV.py, identificador exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2321 | video.hostingcaaguazu.com / 4d4014cdaa5dba75 | ok | ok histórico; repetir | sí | 2027-01-01T12:45:21+00:00 | Muestra multimedia completada; h264 / aac / 1080p / 15.0 s | 82% (47/57) |
### 011 — América Paraguay
- Identidad permanente: PY-008. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://americatv.com.py/ — reference · Registro público de metadatos iptv-org/database (AmericaParaguay.py, identificador exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://americatv.com.py/ver-vivo/ — official · última consulta 2027-01-01T12:42:53+00:00; 0 HLS directos; Página Ver en vivo del canal América Paraguay. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2322 | america-live.argosworkspace.com / 8b60fb2266d3a276 | ok | ok histórico; repetir | sí | 2027-01-01T12:44:54+00:00 | Muestra multimedia completada; h264 / aac / 1080p / 15.0 s | 87% (94/108) |
### 012 — Bruno Masi TV
- Identidad permanente: PY-010. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- http://www.brunomasi.tv/ — reference · Registro público de metadatos iptv-org/database (BrunoMasiTV.py, identificador exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2323 | rds3.desdeparaguay.net / 766b111f95937f22 | failed | ok histórico; repetir | sí | 2027-01-01T12:44:15+00:00 | servidor no accesible | 3% (1/32) |
### 013 — C9N
- Identidad permanente: PY-011. Estado: **SIN SEÑAL**.
- Alternativas registradas: 4; visibles con URL real: 0.
- Próximo paso: Verificar procedencia oficial de los candidatos; después comprobar multimedia..

**Fuentes y referencias:**
- https://www.c9n.com.py/ — reference · Registro público de metadatos iptv-org/database (C9N.py, nombre exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://www.c9n.com.py/envivo/ — official · última consulta 2027-01-01T12:42:14+00:00; 0 HLS directos; C9N: señal en vivo

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 14 | d2b5h5wyivfnfl.cloudfront.net / ac2f099382fc9e9b | failed | failed | no | 2027-01-01T12:43:55+00:00 | DNS no resolvió | 0% (0/30) |
| 15 | d2qsan2ut81n2k.cloudfront.net / 16dea25ce0e0e2c0 | failed | failed | no | 2027-01-01T12:43:55+00:00 | DNS no resolvió | 0% (0/30) |
| 2324 | alba-py-c9n-c9n.stream.mediatiquestream.com / a4b3820a711df1e6 | failed | failed | no | 2027-01-01T12:43:55+00:00 | DNS no resolvió | 0% (0/30) |
| 4171 | alba-py-c9n-c9n.stream.mediatiquestream.com / 426ae25e9d6717d0 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 016 — Cablemás TV
- Identidad permanente: PY-012. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..
- Fuente oficial: sin localizar.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2325 | 59ce1298bfb98.streamlock.net / 742fd531529c63af | failed | failed | no | 2026-12-31T17:52:48+00:00 | servidor no accesible | 0% (0/20) |
### 017 — CAD TV
- Identidad permanente: PY-013. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.concepcionaldia.com/ — reference · Registro público de metadatos iptv-org/database (CADTV.py, identificador exacto). No comprobada directamente durante esta revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2326 | videoserver.tmcreativos.com / 5b0eff8831e114b7 | ok | ok histórico; repetir | sí | 2027-01-01T12:44:17+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 67% (72/108) |
### 018 — Canal 5 TV Max
- Identidad permanente: PY-015. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 2; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://tvmaxsa.com.py/ — reference · Registro público de metadatos iptv-org/database (Canal5TVMax.py, identificador exacto). No comprobada directamente durante esta revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://tvmaxsa.com.py/canal-5/ — official · última consulta 2027-01-01T12:43:14+00:00; 0 HLS directos; Sección En Vivo de Canal 5 TV Max, anunciada en la página oficial.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 19 | video.wilohosting.com / cb3c31e5b03e05f3 | failed | failed | no | 2027-01-01T12:43:55+00:00 | HTTP 404 | 0% (0/30) |
| 2327 | tvmaxsa.com.py / af23236f95a0fa82 | ok | ok histórico; repetir | sí | 2027-01-01T12:44:54+00:00 | Muestra multimedia completada; h264 / aac / 1080p / 15.0 s | 77% (81/105) |
### 022 — Canal Guapa
- Identidad permanente: PY-018. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://canalguapa.tv/ — reference · Registro público de metadatos iptv-org/database (CanalGuapa.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2330 | guapa-live.argosworkspace.com / 9d75f9fa796e1ba7 | ok | ok histórico; repetir | sí | 2027-01-01T12:44:54+00:00 | Muestra multimedia completada; h264 / aac / 1080p / 15.0 s | 88% (95/108) |
### 024 — Cáritas TV
- Identidad permanente: PY-021. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.caritas.com.py/ — reference · Registro público de metadatos iptv-org/database (CaritasTV.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://www.desdeparaguay.com/caritastv — reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2332 | rds3.desdeparaguay.net / 93745ee67e824d75 | failed | failed | no | 2027-01-01T12:44:08+00:00 | servidor no accesible | 12% (4/33) |
### 025 — Central TV
- Identidad permanente: PY-023. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..
- Fuente oficial: sin localizar.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2333 | workingsolutionparaguay.store / 1c2c94805d9a3624 | failed | failed | no | 2027-01-01T12:44:00+00:00 | DNS no resolvió | 0% (0/30) |
### 026 — Choré TV
- Identidad permanente: PY-024. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..
- Fuente oficial: sin localizar.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2334 | nextplayparaguay.live / 1b81040aacaa4b8c | failed | failed | no | 2027-01-01T12:44:00+00:00 | DNS no resolvió | 0% (0/30) |
### 027 — Cosmos TV
- Identidad permanente: PY-026. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://mediosenparaguay.com/tv/cosmos — reference · Proveedor lista Cosmos de Asunción, identidad respecto al canal Cosmos Multimedios pendiente; reproductor informa error. Revisión 22/12/2026; publicación supeditada a identidad y pruebas multimedia.
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.cosmosmultimedios.com.py/ — provider · última consulta 2027-01-01T12:42:16+00:00; 0 HLS directos; Sitio Cosmos con apartados en vivo y televisión; revisar identidad de pista. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2335 | video.hostingcaaguazu.com / a12291654ab5ab49 | ok | failed | no | 2027-01-01T12:45:05+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 84% (75/89) |
### 028 — Del Rey TV
- Identidad permanente: PY-028. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://mediosenparaguay.com/tv/del-rey-tv — provider · última consulta 2027-01-01T12:43:02+00:00; 0 HLS directos; Proveedor Grupo Alfa Comunicaciones enlaza exactamente Del Rey TV; subpágina no accesible en revisión. Revisión 22/12/2026; publicación supeditada a identidad y pruebas multimedia.
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2336 | video.hostingcaaguazu.com / 750cb214916325cf | ok | ok histórico; repetir | sí | 2027-01-01T12:46:51+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.01 s | 98% (106/108) |
### 029 — Dismar Radio TV
- Identidad permanente: PY-030. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- http://radiodismar.tv/ — reference · Registro público de metadatos iptv-org/database (DismarRadioTV.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2337 | rds3.desdeparaguay.net / ba055a78482d9652 | ok | ok histórico; repetir | sí | 2027-01-01T12:43:55+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 24% (8/33) |
### 030 — E40
- Identidad permanente: PY-031. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://estacion40.com.py/ — reference · Registro público de metadatos iptv-org/database (E40.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- www.desdepylabs.com — official · última consulta 2027-01-01T12:42:54+00:00; 0 HLS directos; Reproductor de E40 TV enlazado por Estación 40. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://www.estacion40.com.py/e40tv — official · última consulta 2027-01-01T12:42:54+00:00; 0 HLS directos; Página oficial de E40 TV. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2338 | copacotf.desdeparaguay.net / f880ff2ba0c17789 | failed | ok histórico; repetir | sí | 2027-01-01T12:44:00+00:00 | sin pista de video o audio; h264 / 720p | 0% (0/32) |
### 031 — Educanal
- Identidad permanente: PY-032. Estado: **SIN SEÑAL**.
- Alternativas registradas: 3; visibles con URL real: 0.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://educanalparaguay.com.py/ — official · última consulta 2027-01-01T12:42:15+00:00; 0 HLS directos; reproductor externo: playerv.streaming.com.py; Fuente oficial ya registrada en catálogo nacional anterior.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 32 | 59ce1298bfb98.streamlock.net / ded06db632ea367a | failed | failed | no | 2026-12-31T17:52:53+00:00 | servidor no accesible | 0% (0/20) |
| 33 | cloudtv.streaming.com.py / dde72cc39b7ac885 | ok | failed | no | 2027-01-01T12:44:54+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.02 s | 40% (14/35) |
| 2339 | 190.128.214.97 / ce0aac5e80d50edd | failed | failed | no | 2027-01-01T12:44:08+00:00 | HTTP 403 | 0% (0/108) |
### 034 — Estación Cristal TV
- Identidad permanente: PY-033. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..
- Fuente oficial: sin localizar.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2340 | 59ce1298bfb98.streamlock.net / 80b40732eaaa7a3a | failed | failed | no | 2026-12-31T23:28:38+00:00 | servidor no accesible | 0% (0/20) |
### 035 — Farra Play
- Identidad permanente: PY-034. Estado: **SIN SEÑAL**.
- Alternativas registradas: 3; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- http://www.farra.com.py/ — reference · Registro público de metadatos iptv-org/database (FarraPlay.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://farra.com.py/ — reference · Dominio del medio identificado en Nexonic; confirmar que la emisión corresponde a Farra Play y no solo radio.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 36 | 159.203.148.226 / e79a1e94a20cb0b2 | failed | failed | no | 2027-01-01T12:44:24+00:00 | HTTP 404 | 48% (43/90) |
| 37 | stream.farra.com.py / 587712ff52b1b20e | failed | failed | no | 2027-01-01T12:44:15+00:00 | HTTP 404 | 48% (44/91) |
| 2341 | 159.203.148.226 / 7c599f3095088b57 | failed | failed | no | 2027-01-01T12:44:15+00:00 | HTTP 404 | 48% (43/90) |
### 038 — GCV Canal 10 Guajayví
- Identidad permanente: PY-036. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..
- Fuente oficial: sin localizar.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2342 | nextplayparaguay.live / e270f8c916c1c33f | failed | failed | no | 2027-01-01T12:44:08+00:00 | DNS no resolvió | 0% (0/30) |
### 039 — GO TV
- Identidad permanente: PY-038. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- https://goradio.com.py/gotv/ — provider · última consulta 2027-01-01T12:42:16+00:00; 0 HLS directos; Sección GO TV oficial, comparte programación de radio; confirmar video y no solo audio. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2343 | rds3.desdeparaguay.net / 4e3ff73c1388640b | failed | failed | no | 2027-01-01T04:07:24+00:00 | servidor no accesible | 0% (0/30) |
### 040 — HEi Now
- Identidad permanente: PY-039. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://gentv.desdepylabs.com/External/heinetwork/heitv — provider · última consulta 2027-01-01T12:43:03+00:00; 0 HLS directos; Reproductor HEi TV enlazado desde https://www.lanacion.com.py/heimusica/; confirmar identidad actual antes de aprobar. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.lanacion.com.py/heimusica/ — reference · Página HEi del grupo La Nación, alternativa informativa al antiguo dominio heinow.com.py (redirige a apuestas; evitar). Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2344 | copacogen.desdeparaguay.net / 29f1b9705fc9cf8b | failed | ok histórico; repetir | sí | 2027-01-01T12:44:00+00:00 | sin pista de video o audio; h264 / 720p | 0% (0/35) |
### 041 — Integración TV
- Identidad permanente: PY-040. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..
- Fuente oficial: sin localizar.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2345 | nextplayparaguay.live / d42dd9c7e87f591b | failed | failed | no | 2027-01-01T12:44:15+00:00 | DNS no resolvió | 0% (0/30) |
### 042 — Invasiva TV
- Identidad permanente: PY-041. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://invasivamedia.com — reference · Registro público de metadatos iptv-org/database (InvasivaTV.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2346 | tv-omega-nine.vercel.app / 3e12c61794ba675f | ok | ok histórico; repetir | sí | 2027-01-01T12:44:42+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 83% (69/83) |
### 043 — KOA TV
- Identidad permanente: PY-042. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..
- Fuente oficial: sin localizar.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2347 | panel.dattalive.com / ca12ad869d646b4c | failed | failed | no | 2027-01-01T12:44:00+00:00 | DNS no resolvió | 0% (0/30) |
### 045 — LIM TV
- Identidad permanente: PY-044. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- https://tv.limpy.online/ — reference · Registro público de metadatos iptv-org/database (LIMTV.py, nombre exacto). No comprobada directamente durante esta revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2349 | tv.invasivamedia.com / 4097d3be176bdc40 | failed | failed | no | 2027-01-01T12:44:08+00:00 | HTTP 404 | 0% (0/30) |
### 046 — Los Ángeles TV Radio
- Identidad permanente: PY-045. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://losangelestvradio.com/ — reference · Registro público de metadatos iptv-org/database (LosAngelesTVRadio.py, identificador exacto). No comprobada directamente durante esta revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2350 | stmv6.voxtvhd.com.br / c0a0b9b5daaa3c33 | failed | failed | no | 2027-01-01T12:44:54+00:00 | servidor no accesible | 96% (104/108) |
### 047 — Más TV Encarnación
- Identidad permanente: PY-047. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..
- Fuente oficial: sin localizar.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2351 | 59ce1298bfb98.streamlock.net / 03c6bfcc1efa25e0 | failed | failed | no | 2026-12-31T23:28:44+00:00 | servidor no accesible | 0% (0/20) |
### 048 — Mega TV
- Identidad permanente: PY-049. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://megacadena.com.py/tv/ — reference · Registro público de metadatos iptv-org/database (MegaTV.py, nombre exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2352 | www.desde-paraguay.com / ccef48841413abf9 | ok | ok histórico; repetir | sí | 2027-01-01T12:44:24+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 78% (71/91) |
### 049 — MiTV
- Identidad permanente: PY-050. Estado: **SIN SEÑAL**.
- Alternativas registradas: 3; visibles con URL real: 0.
- Próximo paso: Consultar la distribución oficial; no eludir restricciones de acceso..

**Fuentes y referencias:**
- https://cadenadelsuritapua.com.py/mitv-hd/ — reference · Registro público de metadatos iptv-org/database (MiTV.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 50 | rds3.desdeparaguay.net / 621d2231bd3a2c82 | failed | failed | no | 2027-01-01T12:44:24+00:00 | servidor no accesible | 0% (0/30) |
| 51 | tigocloud.desdeparaguay.net / fddea0c3091a0395 | failed | failed | no | 2027-01-01T12:44:50+00:00 | servidor no accesible | 0% (0/92) |
| 2353 | 190.128.214.97 / f9f947b9edabc3ec | failed | failed | no | 2027-01-01T12:44:24+00:00 | HTTP 403 | 0% (0/108) |
### 052 — Monumental TV
- Identidad permanente: PY-051. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 3; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- www.desdepylabs.com — official · última consulta 2027-01-01T12:42:55+00:00; 0 HLS directos; Reproductor de Monumental TV enlazado desde su página oficial. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://www.monumental.com.py/tv — official · última consulta 2027-01-01T12:42:55+00:00; 0 HLS directos; Página oficial de Monumental TV. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 53 | rds3gen.desdeparaguay.net / 7ff35dad16fd733a | failed | ok histórico; repetir | sí | 2027-01-01T12:43:55+00:00 | sin pista de video o audio; h264 / 720p | 0% (0/67) |
| 2354 | copacogen.desdeparaguay.net / 2b019718af55bee8 | failed | failed | no | 2027-01-01T12:44:08+00:00 | sin pista de video o audio; h264 / 720p | 0% (0/30) |
| 4232 | 190.128.214.97 / 67bfc70425b00e32 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 054 — Ñande Portetepe TV
- Identidad permanente: PY-052. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://mediosenparaguay.com/tv/nande-portetepe-tv — provider · última consulta 2027-01-01T12:42:18+00:00; 0 HLS directos; Página del proveedor identifica canal de J. Augusto Saldívar; reproductor informa error; revisar futuras recuperaciones. Revisión 22/12/2026; publicación supeditada a identidad y pruebas multimedia.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2355 | video.hostingcaaguazu.com / 90771e314317512d | failed | failed | no | 2027-01-01T12:44:15+00:00 | HTTP 404 | 0% (0/31) |
### 055 — Ñandejara Ne&#x27;e TV
- Identidad permanente: PY-053. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nandejaranee.org/ — official · última consulta 2027-01-01T12:42:56+00:00; 0 HLS directos; reproductor externo: www.desdepylabs.com; Fundación Ñandejara Ñe&#x27;e; identifica su reproductor TV. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.desdepylabs.com/External/video/nandejaraneetv — official · última consulta 2027-01-01T12:42:57+00:00; 0 HLS directos; Reproductor de la TV enlazado desde la fundación. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2356 | copacogen.desdeparaguay.net / 2f0c12d9c683da07 | failed | ok histórico; repetir | sí | 2027-01-01T12:44:33+00:00 | sin pista de video o audio; h264 / 720p | 0% (0/30) |
### 056 — Ñandutí TV
- Identidad permanente: PY-054. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 2; visibles con URL real: 2.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nanduti.com.py/nanduti-tv/ — official · última consulta 2027-01-01T12:43:15+00:00; error HTTPError; Página del medio identificada en el catálogo de evidencia Nexonic; no se autoriza CDN ajeno sin evidencia adicional.
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 57 | nanduti.b-cdn.net / 855c7db19b2ea6ad | ok | ok histórico; repetir | sí | 2027-01-01T12:44:42+00:00 | Muestra multimedia completada; h264 / aac / 1080p / 15.0 s | 7% (8/108) |
| 2357 | nanduti.b-cdn.net / dab758bc04170da8 | ok | ok histórico; repetir | sí | 2027-01-01T12:44:24+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 7% (8/108) |
### 058 — Next HD
- Identidad permanente: PY-056. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 2; visibles con URL real: 2.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://nexthdpy.blogspot.com/ — reference · Anuncio del canal NEXT HD en TV Abierta Paraguay; no demuestra HLS público. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 59 | live.enhdtv.com / d4d99894d328f8bb | ok | ok histórico; repetir | sí | 2027-01-01T12:45:05+00:00 | Muestra multimedia completada; h264 / aac / 1080p / 15.0 s | 91% (98/108) |
| 2358 | edge.enhdtv.com / 3f231a1d0836cdec | ok | ok histórico; repetir | sí | 2027-01-01T12:44:54+00:00 | Muestra multimedia completada; h264 / aac / 1080p / 15.0 s | 92% (99/108) |
### 062 — Oasis TV
- Identidad permanente: PY-059. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2360 | video.hostingcaaguazu.com / c17e34f3e416b8fc | ok | ok histórico; repetir | sí | 2027-01-01T12:45:43+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 60% (58/97) |
### 063 — Obedira TV
- Identidad permanente: PY-148. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- https://tvonline.com.py/tv/obediratv.html — provider · última consulta 2027-01-01T12:42:22+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- https://www.obedira.com.py/page/obediratv/ — reference · Página oficial de Obedira TV; reproductor externo de Facebook, no equivale a HLS abierto. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2361 | 59ce1298bfb98.streamlock.net / 023ebdfda60b421e | failed | failed | no | 2027-01-01T12:44:00+00:00 | servidor no accesible | 0% (0/21) |
### 064 — Occidental TV
- Identidad permanente: PY-060. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.occidentaltv.com.py/ — official · última consulta 2027-01-01T12:42:57+00:00; 1 HLS directos; Página oficial de Occidental TV. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2362 | video.wilohosting.com / d82f6cd3ecd20ea2 | ok | ok histórico; repetir | sí | 2027-01-01T12:45:03+00:00 | Muestra multimedia completada; h264 / aac / 614p / 15.0 s | 83% (74/89) |
### 065 — Oviedo TV
- Identidad permanente: PY-061. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://tvonline.com.py/tv/oviedotv.html — provider · última consulta 2027-01-01T12:42:24+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- https://www.oviedotv.com.py/ — reference · Registro público de metadatos iptv-org/database (OviedoTV.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2363 | video.wilohosting.com / fdbbc6db024780eb | failed | failed | no | 2027-01-01T12:45:35+00:00 | HTTP 404 | 90% (97/108) |
### 066 — Panambi Vera TV
- Identidad permanente: PY-149. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- https://tvonline.com.py/tv/panambiveratv.html — provider · última consulta 2027-01-01T12:42:31+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2364 | video.hostingcaaguazu.com / d3b5066265ab27e2 | failed | failed | no | 2027-01-01T12:44:08+00:00 | HTTP 404 | 0% (0/30) |
### 070 — Popu TV
- Identidad permanente: PY-067. Estado: **SIN SEÑAL**.
- Alternativas registradas: 2; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://www.popular.com.py/2025/05/01/se-estreno-popu-tv-y-atende-como-arranco-con-no-pense-pasar-x-esto/ — reference · La publicación del grupo identifica Popu TV y sus emisiones sociales; no confundir con GEN. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 71 | copacogen.desdeparaguay.net / b4bcf85691943886 | failed | failed | no | 2027-01-01T12:44:15+00:00 | sin pista de video o audio; h264 / 720p | 0% (0/30) |
| 2367 | 190.108.83.69 / d1a95e6f31ad2640 | failed | failed | no | 2027-01-01T12:44:08+00:00 | HTTP 404 | 0% (0/30) |
### 072 — Productiva TV
- Identidad permanente: PY-068. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 2; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://productiva.tv/ — reference · Registro público de metadatos iptv-org/database (ProductivaTV.py, identificador exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2368 | copacoradios.desdeparaguay.net / 8e20d5b68a8a5efa | ok | ok histórico; repetir | sí | 2027-01-01T12:44:32+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 20% (7/35) |
| 4233 | 190.128.214.97 / 5833785345d14a45 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 073 — Radio Colmenar 92.5 FM TV
- Identidad permanente: PY-071. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://radiocolmenar.com.py/tv-en-vivo/ — official · última consulta 2027-01-01T12:42:59+00:00; 1 HLS directos; Página oficial identifica señal de televisión por streaming; web reciente indica no disponible; no asumir imagen. Revisión 22/12/2026; publicación supeditada a identidad y pruebas multimedia.
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2369 | tvdatta.com / 9f5bfd19f7752856 | ok | ok histórico; repetir | sí | 2027-01-01T12:45:05+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 99% (107/108) |
### 074 — Radio Guairá TV
- Identidad permanente: PY-073. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://radioguairafm.com/ — reference · Web actual de Radio Guairá FM 103.5 Villarrica; anuncia Estudio en Vivo, no hay HLS de TV confirmado. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://radios.com.py/guairafm — reference · Directorio alternativo, no prueba de disponibilidad de video actual. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://radiosdeparaguay.com.py/guaira-fm/ — provider · última consulta 2027-01-01T12:43:03+00:00; 0 HLS directos; reproductor externo: inliveserver.com; Directorio con sección separada de TV Guairá FM y audio; verificar autorización e identidad antes de publicar. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.radioguaira.com/radio-guaira-tv/ — reference · Registro público de metadatos iptv-org/database (RadioGuairaTV.py, identificador exacto). No comprobada directamente durante esta revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2370 | tvdatta.com / 8da8ca8662accf6c | ok | ok histórico; repetir | sí | 2027-01-01T12:45:21+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 98% (106/108) |
### 075 — Radio San Cristóbal TV
- Identidad permanente: PY-075. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2371 | video.wilohosting.com / 866d99662725a154 | ok | ok histórico; repetir | sí | 2027-01-01T12:45:52+00:00 | Muestra multimedia completada; h264 / aac / 614p / 15.0 s | 99% (107/108) |
### 076 — Radio TV El Arca del Pacto
- Identidad permanente: PY-076. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://arcadelpactofm.com/ — reference · Registro público de metadatos iptv-org/database (RadioTVElArcadelPacto.py, identificador exacto). No comprobada directamente durante esta revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2372 | video.wilohosting.com / 4b083c1d7c60cf1f | failed | ok histórico; repetir | sí | 2027-01-01T12:44:08+00:00 | HTTP 404 | 0% (0/30) |
### 077 — RB TV
- Identidad permanente: PY-077. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://mediosenparaguay.com/tv/rb-tv — provider · última consulta 2027-01-01T12:43:06+00:00; 0 HLS directos; Proveedor Grupo Alfa Comunicaciones enlaza exactamente RB TV; subpágina no accesible en revisión. Revisión 22/12/2026; publicación supeditada a identidad y pruebas multimedia.
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2373 | video.hostingcaaguazu.com / 09feebb8c33c97e5 | ok | ok histórico; repetir | sí | 2027-01-01T12:44:42+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.01 s | 9% (3/32) |
### 078 — RCC TV
- Identidad permanente: PY-078. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 2; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://rcc.com.py/tv-envivo/ — reference · Página oficial comparte dos reproductores (RCC TV y TV Chaqueña); confirmar identidad por separado, no aprobar por coincidencia genérica.
- https://rcc.com.py/tv/ — official · última consulta 2027-01-01T12:43:15+00:00; 0 HLS directos; reproductor externo: www.desdepylabs.com; Fuente oficial ya registrada en catálogo nacional anterior.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 79 | copacoradios.desdeparaguay.net / 00289a661e572f12 | ok | ok histórico; repetir | sí | 2027-01-01T12:44:42+00:00 | Muestra multimedia completada; h264 / aac / 1080p / 15.0 s | 23% (8/35) |
| 2374 | 59ce1298bfb98.streamlock.net / d4af68f6ca352796 | failed | failed | no | 2026-12-31T23:28:49+00:00 | servidor no accesible | 0% (0/20) |
### 080 — RCN TV
- Identidad permanente: PY-079. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- https://www.rcn.com.py/ — reference
- https://www.rcn.com.py/tv/ — official · última consulta 2027-01-01T12:42:08+00:00; 0 HLS directos; Sección RCN TV Paraguay en vivo. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2375 | 59ce1298bfb98.streamlock.net / 07cc12d6f68088ae | failed | failed | no | 2027-01-01T04:07:04+00:00 | servidor no accesible | 0% (0/20) |
### 081 — Red Digital
- Identidad permanente: PY-080. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.reddigitalsanpedro.com.py/ — provider · última consulta 2027-01-01T12:43:06+00:00; 1 HLS directos; Portada identifica Red Digital San Pedro TV en vivo; revisar que el HLS corresponda a ese canal. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2376 | video.hostingcaaguazu.com / 8f546fdcafb7bcda | ok | ok histórico; repetir | sí | 2027-01-01T12:45:33+00:00 | Muestra multimedia completada; h264 / aac / 1080p / 15.0 s | 82% (74/90) |
### 082 — Red Interior TV
- Identidad permanente: PY-081. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://redinteriortv.com/ — reference · Registro público de metadatos iptv-org/database (RedInteriorTV.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2377 | video.wilohosting.com / b07f914763d0f425 | ok | ok histórico; repetir | sí | 2027-01-01T12:45:33+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.01 s | 99% (107/108) |
### 083 — Regional TV Yaguarón
- Identidad permanente: PY-082. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 2; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://mediosenparaguay.com/tv/regional-tv — provider · última consulta 2027-01-01T12:43:17+00:00; 0 HLS directos; Proveedor Grupo Alfa Comunicaciones de Yaguarón enlaza Regional TV; subpágina no accesible en revisión. Revisión 22/12/2026; publicación supeditada a identidad y pruebas multimedia.
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://regionaltvyaguaron.com.py/ — reference · Portal Regional TV Yaguarón identificado, no accesible en revisión. Revisión 22/12/2026; publicación supeditada a identidad y pruebas multimedia.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2378 | video.hostingcaaguazu.com / 8e17edbf84d373a8 | suspect | ok histórico; repetir | sí | 2027-01-01T12:46:05+00:00 | muestra predominantemente negra, congelada o silenciosa; requiere revisión; h264 / aac / 720p / 15.0 s | 84% (91/108) |
| 4234 | 190.128.214.97 / e8a5d2c63610877e | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 084 — República TV
- Identidad permanente: PY-083. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.republicafmtv.com.py/ — reference · Registro público de metadatos iptv-org/database (RepublicaTV.py, identificador exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://www.republicafmtv.com.py/republica-tv — reference · Página del medio dedicada a República TV; pendiente HLS de video. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2379 | rds3.desdeparaguay.net / b75a61b609622105 | suspect | ok histórico; repetir | sí | 2027-01-01T12:44:00+00:00 | muestra predominantemente negra, congelada o silenciosa; requiere revisión; h264 / aac / 720p / 15.0 s | 12% (4/33) |
### 085 — RTV 12
- Identidad permanente: PY-085. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..
- Fuente oficial: sin localizar.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2380 | 59ce1298bfb98.streamlock.net / 8ccb6587af017742 | failed | failed | no | 2027-01-01T04:07:09+00:00 | servidor no accesible | 0% (0/20) |
### 086 — Senado TV
- Identidad permanente: PY-086. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- http://www.senado.gov.py/index.php/menu-contenido/listado-de-categoria-contenido/198-sesion-en-vivo — reference · Registro público de metadatos iptv-org/database (SenadoTV.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.senado.gov.py/ — reference
- https://www.senado.gov.py/index.php/enlaces-adicionales/sub-menu-categoria-contenido/sesion-en-vivo.html — reference · Sesiones en vivo del Senado, con YouTube; no extraer URLs temporales. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2381 | vid.hls.protv.ro / 20b493c0f0a5578a | pending | identity_pending | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 092 — Somos del Este TV
- Identidad permanente: PY-089. Estado: **SIN SEÑAL**.
- Alternativas registradas: 2; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..

**Fuentes y referencias:**
- play.google.com — reference · Ficha pública del aplicativo Somos del Este TV, no extraer señal interna ni tratar como M3U. Revisión 22/12/2026; publicación supeditada a identidad y pruebas multimedia.
- https://somosdeleste.com.py/ — reference · Dominio histórico de Somos del Este TV; sin acceso en la revisión. Revisión 22/12/2026; publicación supeditada a identidad y pruebas multimedia.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 93 | 59ce1298bfb98.streamlock.net / 78c475819a132e2c | failed | failed | no | 2027-01-01T12:43:50+00:00 | servidor no accesible | 0% (0/20) |
| 2383 | 59ce1298bfb98.streamlock.net / 8278eef4cbd2804f | failed | failed | no | 2027-01-01T04:07:14+00:00 | servidor no accesible | 0% (0/20) |
### 094 — Suceso TV
- Identidad permanente: PY-090. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 2; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://radiosuceso.com/sucesotv/ — reference · Registro público de metadatos iptv-org/database (SucesoTV.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 95 | live.enhdtv.com / 861c66bf06fb5976 | ok | ok histórico; repetir | sí | 2027-01-01T12:44:42+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 79% (84/107) |
| 2384 | 59ce1298bfb98.streamlock.net / 3f0777b6d9138d60 | failed | failed | no | 2027-01-01T12:43:55+00:00 | servidor no accesible | 0% (0/21) |
### 096 — SUR TV Itapúa
- Identidad permanente: PY-091. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.snt.com.py/noticia/sur-tv-celebra-50-anos-de-trayectoria/ — reference · El grupo SNT confirma continuidad de Sur TV de Encarnación; sin enlace de emisión directa en el artículo. Revisión 22/12/2026; publicación supeditada a identidad y pruebas multimedia.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2385 | 45.170.130.224 / 36f3e800578105b9 | ok | audio_only | no | 2027-01-01T12:45:07+00:00 | Muestra multimedia completada; mpeg2video / mp2 / 480p / 15.0 s | 99% (107/108) |
### 104 — Tropicalia 93.9 FM
- Identidad permanente: PY-095. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.tropicalia.com.py/ — reference · Registro público de metadatos iptv-org/database (Tropicalia939FM.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2388 | 45.184.109.10 / ca9e24a18d45a4d1 | failed | ok histórico; repetir | sí | 2027-01-01T12:45:03+00:00 | ffprobe sin acceso o sin decodificación | 0% (0/99) |
### 105 — TV Aire
- Identidad permanente: PY-096. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 2; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://video.hostingcaaguazu.com:2020/public/tvairepy — reference · Registro público de metadatos iptv-org/database (TVAire.py, identificador exacto). No comprobada directamente durante esta revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2389 | video.hostingcaaguazu.com / ca013f8df1ec8bb8 | ok | ok histórico; repetir | sí | 2027-01-01T12:46:15+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 94% (102/108) |
| 4236 | 190.128.214.97 / bc3005e4c5c49cc8 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 106 — TV Cámara
- Identidad permanente: PY-097. Estado: **SIN SEÑAL**.
- Alternativas registradas: 3; visibles con URL real: 0.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- http://tv.diputados.gov.py/ — reference · Registro público de metadatos iptv-org/database (TVCamara.py, nombre exacto). No comprobada directamente durante esta revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://diputados.gov.py/ — reference
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.youtube.com/@tvcamarahcd — reference · Canal de TV Cámara; no extraer HLS temporal ni confundir sesión puntual con canal lineal. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 107 | 45.170.130.224 / 91e465bb8822eba1 | ok | audio_only | no | 2027-01-01T12:45:21+00:00 | Muestra multimedia completada; mpeg2video / mp2 / 480p / 15.0 s | 68% (73/108) |
| 2390 | 158.172.217.18 / 9d1bf7feabaeb27e | ok | audio_only | no | 2027-01-01T12:45:07+00:00 | Muestra multimedia completada; mpeg2video / mp2 / 480p / 15.0 s | 69% (74/108) |
| 4174 | 45.184.109.10 / 78dba28713d6919d | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 108 — TV Canindeyú
- Identidad permanente: PY-098. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2391 | video.hostingcaaguazu.com / 4faec5cfa12dfcc6 | ok | ok histórico; repetir | sí | 2027-01-01T12:46:36+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 80% (86/108) |
### 109 — TVS
- Identidad permanente: PY-099. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Buscar una nueva señal oficial y volver a comprobar; conservar identidad..
- Fuente oficial: sin localizar.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2392 | tigocloud.desdeparaguay.net / 2ba7295ac4011991 | failed | failed | no | 2027-01-01T12:45:02+00:00 | servidor no accesible | 0% (0/92) |
### 110 — UGA TV
- Identidad permanente: PY-100. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..
- Fuente oficial: sin localizar.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2393 | tigocloud.desdeparaguay.net / b1ab362805f2e6f3 | ok | ok histórico; repetir | sí | 2027-01-01T12:44:17+00:00 | Muestra multimedia completada; h264 / aac / 1080p / 15.0 s | 82% (75/91) |
### 116 — Unión TV
- Identidad permanente: PY-102. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://uniontv.com.py/ — official · última consulta 2027-01-01T12:43:00+00:00; 0 HLS directos; reproductor externo: www.desdepylabs.com; Sitio del canal Unión TV. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://www.desdepylabs.com/External/video/800tv — official · última consulta 2027-01-01T12:43:02+00:00; 0 HLS directos; Reproductor de Unión TV enlazado desde su sitio. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2395 | tigocloud.desdeparaguay.net / e2683c19dbccace1 | suspect | ok histórico; repetir | sí | 2027-01-01T12:45:15+00:00 | muestra predominantemente negra, congelada o silenciosa; requiere revisión; h264 / aac / 720p / 15.0 s | 31% (20/65) |
### 117 — UniRadio TV
- Identidad permanente: PY-103. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://nexonic-technologies.github.io/nexonic-iptv/playlists/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- https://www.uniradiopy.com/ — reference · Registro público de metadatos iptv-org/database (UniRadioTV.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2396 | video.hostingcaaguazu.com / f7bb37f0a2122906 | ok | ok histórico; repetir | sí | 2027-01-01T12:46:26+00:00 | Muestra multimedia completada; h264 / aac / 720p / 15.0 s | 79% (85/108) |
### 118 — Venus Media
- Identidad permanente: PY-105. Estado: **Muestra técnica OK; Samsung pendiente**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Prueba Samsung de la alternativa que superó el checker..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://raw.githubusercontent.com/IamJony/IPTVListaLibre/refs/heads/main/es_unificado.m3u — catalog_reference
- teleonline.github.io — catalog_reference
- https://www.venus.com.py/ — reference · Registro público de metadatos iptv-org/database (VenusMedia.py, identificador exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://www.venus.com.py/envivo — provider · última consulta 2027-01-01T12:43:19+00:00; 0 HLS directos; Sección En Vivo en Venus Media con reproductor externo; verificar que sea video, no radio. Revisión 22/12/2026; la página no certifica reproducción Samsung.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2397 | tigocloud.desdeparaguay.net / 08c480aeb385d9f5 | ok | ok histórico; repetir | sí | 2027-01-01T12:44:32+00:00 | Muestra multimedia completada; h264 / aac / 1080p / 15.0 s | 89% (82/92) |
### 119 — Villa Elisa Radio TV
- Identidad permanente: PY-106. Estado: **Señal histórica/en gracia publicada**.
- Alternativas registradas: 1; visibles con URL real: 1.
- Próximo paso: Validar en Samsung; mantener el historial y la señal publicada..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://villaelisaradiotv.com.py/ — reference · Registro público de metadatos iptv-org/database (VillaElisaRadioTV.py, identificador exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 2398 | copacogen.desdeparaguay.net / 41bfa36d55d899b7 | failed | ok histórico; repetir | sí | 2027-01-01T12:44:24+00:00 | sin pista de video o audio; h264 / 720p | 0% (0/30) |
### 2011 — Canal 11 Yvy Pytã TV
- Identidad permanente: PY-118. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2035 — Fiera TV
- Identidad permanente: PY-035. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://m3u.cl/lista-iptv-paraguay.php — reference
- Sin ninguna URL registrada.
### 2039 — Limpio Digital TV
- Identidad permanente: PY-138. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://limpiodigital.com.py/ — reference · Registro público de metadatos iptv-org/database (LimpioDigitalTV.py, nombre exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2059 — Radio Iguazú TV
- Identidad permanente: PY-074. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://teleparaguay.com.py/ — reference
- Sin ninguna URL registrada.
### 2081 — Urbana TV
- Identidad permanente: PY-NUEVO-2081. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://worldtvchannels.com/country/py — reference
- https://www.urbana.com.py/ — reference · Registro público de metadatos iptv-org/database (UrbanaTV.py, nombre exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2182 — AlberdiNET TV
- Identidad permanente: PY-109. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2183 — Areguá TV
- Identidad permanente: PY-009. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://m3u.cl/lista-iptv-paraguay.php — reference
- Sin ninguna URL registrada.
### 2184 — Artigas TV Online
- Identidad permanente: PY-111. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2185 — Caaguazú TV
- Identidad permanente: PY-113. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://paraguayonline.net/caaguazuradiodigital/ — provider · última consulta 2027-01-01T12:42:22+00:00; 0 HLS directos; Directorio identifica Caaguazú Radio y TV; candidato, no aprobación automática. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- Sin ninguna URL registrada.
### 2186 — Cadena Master TV
- Identidad permanente: PY-144. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://tvonline.com.py/tv/cadenamastertv.html — provider · última consulta 2027-01-01T12:42:26+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- Sin ninguna URL registrada.
### 2187 — Cambyretá TV
- Identidad permanente: PY-014. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://teleparaguay.com.py/ — reference
- Sin ninguna URL registrada.
### 2188 — Campo 9 Online
- Identidad permanente: PY-114. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2189 — Canal 10 Atyrá
- Identidad permanente: PY-115. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2190 — Canal 10 CTS
- Identidad permanente: PY-116. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://www.cts.com.py/ — reference · Registro público de metadatos iptv-org/database (Canal10CTS.py, nombre exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2191 — Canal 11 Damoa TV Regional
- Identidad permanente: PY-117. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2192 — Canal 15 San Joaquín
- Identidad permanente: PY-119. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2193 — Canal 16 Fernando de la Mora
- Identidad permanente: PY-120. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2194 — Canal 2 CCV
- Identidad permanente: PY-121. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2195 — Canal 2 Teve
- Identidad permanente: PY-122. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2196 — Canal 4 Iturbe
- Identidad permanente: PY-123. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2197 — Canal 4 TVCSA
- Identidad permanente: PY-124. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://tvcsa.com.py/ — reference · Registro público de metadatos iptv-org/database (Canal4TVCSA.py, nombre exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2198 — Canal 40 TV Concepción
- Identidad permanente: PY-125. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://tvconcepcion.com/tv — official · última consulta 2027-01-01T12:42:17+00:00; 0 HLS directos; reproductor externo: playerv.streaming.com.py; Página TV enlazada como Asistir por TV Concepción Canal 40 en su sitio oficial.
- https://www.tvconcepcion.com/ — reference · Registro público de metadatos iptv-org/database (Canal40TVConcepcion.py, nombre exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2199 — Canal 41 TV Cable Color Caaguazú
- Identidad permanente: PY-126. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2200 — Canal 6 Multimedios
- Identidad permanente: PY-127. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2201 — Canal 7 TV Cable Caaguazú
- Identidad permanente: PY-128. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://tvonline.com.py/tv/canal7tvcablecaaguazu.html — provider · última consulta 2027-01-01T12:42:25+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- Sin ninguna URL registrada.
### 2202 — Canal de Salvación TV
- Identidad permanente: PY-129. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://canaldesalvacion.org/ — reference · Registro público de metadatos iptv-org/database (CanaldeSalvacionTV.py, nombre exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2203 — Canal Noticias PY
- Identidad permanente: PY-019. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2204 — Causa Común
- Identidad permanente: PY-022. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://teleparaguay.com.py/ — reference
- Sin ninguna URL registrada.
### 2205 — CBC Canal 8
- Identidad permanente: PY-112. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2206 — Cordillera Noticias
- Identidad permanente: PY-025. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://teleparaguay.com.py/ — reference
- Sin ninguna URL registrada.
### 2207 — Costanera TV
- Identidad permanente: PY-027. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://m3u.cl/lista-iptv-paraguay.php — reference
- Sin ninguna URL registrada.
### 2208 — Diario La Jornada
- Identidad permanente: PY-029. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://teleparaguay.com.py/ — reference
- Sin ninguna URL registrada.
### 2209 — DMpy
- Identidad permanente: PY-130. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://digitalmediapy.com/ — reference · Registro público de metadatos iptv-org/database (DMpy.py, nombre exacto). No comprobada directamente durante esta revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2210 — El Observador TV
- Identidad permanente: PY-131. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://tvonline.com.py/tv/elobservador.html — provider · última consulta 2027-01-01T12:42:30+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- https://www.observador.com.py/ — reference · Registro público de metadatos iptv-org/database (ElObservadorTV.py, nombre exacto). No comprobada directamente durante esta revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2211 — Emprende TV
- Identidad permanente: PY-132. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- http://www.emprendetvonline.com/ — reference · Registro público de metadatos iptv-org/database (EmprendeTV.py, nombre exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2212 — En Lengua de Señas TV
- Identidad permanente: PY-133. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://enlenguadesenastv.com/ — reference · Registro público de metadatos iptv-org/database (EnLenguadeSenasTV.py, nombre exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2213 — Estación Radio TV
- Identidad permanente: PY-134. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://radioestacion.com.py/ — provider · última consulta 2027-01-01T12:42:22+00:00; 0 HLS directos; Página de Estación Radio y TV de Red Suceso Multimedios; confirmar video del canal concreto. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://teleparaguay.com.py/ — reference
- Sin ninguna URL registrada.
### 2214 — Fe TV
- Identidad permanente: PY-136. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2215 — FM Frutillar TV
- Identidad permanente: PY-135. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- http://www.fmfrutillar.com/ — reference · Registro público de metadatos iptv-org/database (FMFrutillarTV.py, nombre exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2216 — Fuente Paraguay TV
- Identidad permanente: PY-137. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://fuenteparaguay.com/v2/ — reference · Portal Fuente Paraguay; pendiente verificar emisión lineal actual. Revisión 22/12/2026; la página no certifica reproducción Samsung.
- Sin ninguna URL registrada.
### 2218 — Local TV
- Identidad permanente: PY-145. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://tvonline.com.py/tv/localtv.html — provider · última consulta 2027-01-01T12:42:34+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- Sin ninguna URL registrada.
### 2219 — Luque Puroite Radio TV
- Identidad permanente: PY-139. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://luquepuroite.com/ — reference · Registro público de metadatos iptv-org/database (LuquePuroiteRadioTV.py, nombre exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2220 — Magazine Global
- Identidad permanente: PY-046. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://teleparaguay.com.py/ — reference
- Sin ninguna URL registrada.
### 2221 — Max Plus TV
- Identidad permanente: PY-140. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2222 — Mbokayaty TV
- Identidad permanente: PY-048. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://tvonline.com.py/tv/mbocayatytv.html — provider · última consulta 2027-01-01T12:42:32+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- Sin ninguna URL registrada.
### 2223 — Mil Ideas TV Canal 10
- Identidad permanente: PY-141. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2224 — Miranda Radio TV
- Identidad permanente: PY-146. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://tvonline.com.py/tv/miranda.html — provider · última consulta 2027-01-01T12:42:35+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- Sin ninguna URL registrada.
### 2225 — Misión TV Digital
- Identidad permanente: PY-142. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://emisorasdelparaguay.com/misiontvhd/ — reference · Registro público de metadatos iptv-org/database (MisionTVDigital.py, nombre exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2226 — Natalicio TV
- Identidad permanente: PY-055. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://teleparaguay.com.py/ — reference
- Sin ninguna URL registrada.
### 2227 — NetPlayGo
- Identidad permanente: PY-147. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://tvonline.com.py/tv/netplaygo.html — provider · última consulta 2027-01-01T12:42:45+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- Sin ninguna URL registrada.
### 2228 — NotiFranco
- Identidad permanente: PY-057. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://teleparaguay.com.py/ — reference
- Sin ninguna URL registrada.
### 2229 — Paraná Medios
- Identidad permanente: PY-063. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://teleparaguay.com.py/ — reference
- Sin ninguna URL registrada.
### 2230 — Paraná TV
- Identidad permanente: PY-064. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://teleparaguay.com.py/ — reference
- Sin ninguna URL registrada.
### 2231 — PDS Radio y TV
- Identidad permanente: PY-150. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://tvonline.com.py/tv/pdsradiotv.html — provider · última consulta 2027-01-01T12:42:48+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- Sin ninguna URL registrada.
### 2232 — PLRA TV
- Identidad permanente: PY-066. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://teleparaguay.com.py/ — reference
- Sin ninguna URL registrada.
### 2233 — Progreso TV
- Identidad permanente: PY-069. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://teleparaguay.com.py/ — reference
- Sin ninguna URL registrada.
### 2234 — Pykasu Radio TV
- Identidad permanente: PY-070. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://mediosenparaguay.com/tv/pykasu-radio-tv — provider · última consulta 2027-01-01T12:42:19+00:00; 0 HLS directos; Página del proveedor identifica canal de La Paloma, Canindeyú; reproductor informa error. Revisión 22/12/2026; publicación supeditada a identidad y pruebas multimedia.
- Sin ninguna URL registrada.
### 2235 — Radio Ciudad TV
- Identidad permanente: PY-151. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://tvonline.com.py/tv/radiociudadtv.html — provider · última consulta 2027-01-01T12:42:49+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- Sin ninguna URL registrada.
### 2236 — Radio Fénix TV
- Identidad permanente: PY-072. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://mediosenparaguay.com/tv/radio-fenix-tv — provider · última consulta 2027-01-01T12:42:20+00:00; 0 HLS directos; Página del proveedor identifica Radio Fénix TV de Yaguarón; reproductor informa error. Revisión 22/12/2026; publicación supeditada a identidad y pruebas multimedia.
- https://tvonline.com.py/tv/radiofenixyaguaron.html — provider · última consulta 2027-01-01T12:42:33+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- Sin ninguna URL registrada.
### 2237 — Radio Miguelita TV
- Identidad permanente: PY-143. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://mediosenparaguay.com/tv/radio-miguelita-tv — reference · Proveedor indica Capital Federal, Argentina; origen/identidad pendientes, no eliminar registro ni aprobar señal. Revisión 22/12/2026; publicación supeditada a identidad y pruebas multimedia.
- Sin ninguna URL registrada.
### 2238 — Red Activa Paraguay TV
- Identidad permanente: PY-152. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://redactivaparaguay.com.py/tv/ — reference · Sitio oficial enlaza exactamente https://tvonline.com.py/tv/redactivaparaguay.html (proveedor ya registrado). Revisión 22/12/2026; la página no certifica reproducción Samsung.
- https://tvonline.com.py/tv/redactivaparaguay.html — provider · última consulta 2027-01-01T12:42:50+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- Sin ninguna URL registrada.
### 2239 — Renueva TV
- Identidad permanente: PY-153. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://tvonline.com.py/tv/renuevatv.html — provider · última consulta 2027-01-01T12:42:50+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- Sin ninguna URL registrada.
### 2240 — Rewind
- Identidad permanente: PY-084. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://m3u.cl/lista-iptv-paraguay.php — reference
- Sin ninguna URL registrada.
### 2241 — Simplemente Cielo TV
- Identidad permanente: PY-154. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://simplementecielo.com.py/tv/ — reference · Registro público de metadatos iptv-org/database (SimplementeCieloTV.py, nombre exacto). No comprobada directamente durante esta revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://tvonline.com.py/tv/simplementecielo.html — provider · última consulta 2027-01-01T12:42:51+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- Sin ninguna URL registrada.
### 2242 — TN Noticias
- Identidad permanente: PY-093. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://teleparaguay.com.py/ — reference
- Sin ninguna URL registrada.
### 2243 — Vamo al Aire TV
- Identidad permanente: PY-104. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://mediosenparaguay.com/tv/vamo-al-aire-tv — provider · última consulta 2027-01-01T12:42:20+00:00; 0 HLS directos; Página del proveedor identifica el canal de Paraguarí; reproductor informa error. Revisión 22/12/2026; publicación supeditada a identidad y pruebas multimedia.
- https://tvonline.com.py/tv/vamoalairetv.html — provider_direct
- https://tvonline.com.py/vamoalairetv/ — provider · última consulta 2027-01-01T12:42:39+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- Sin ninguna URL registrada.
### 2244 — Xpress TV
- Identidad permanente: PY-108. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://mediosenparaguay.com/tv/xpress-tv — provider · última consulta 2027-01-01T12:42:21+00:00; 0 HLS directos; Página del proveedor identifica Xpress TV de Paraguarí; reproductor informa error. Revisión 22/12/2026; publicación supeditada a identidad y pruebas multimedia.
- https://tvonline.com.py/tv/paraguaritv.html — provider · última consulta 2027-01-01T12:42:47+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- Sin ninguna URL registrada.
### 2246 — TVL Lambaré
- Identidad permanente: PY-NUEVO-2069. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2247 — RCC Chaqueña
- Identidad permanente: PY-NUEVO-2070. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://rcc.com.py/tv-envivo/ — reference · Posible referencia al medio RCC; no fusionar con TV Chaqueña sin confirmar.
- Sin ninguna URL registrada.
### 2248 — Radio Concierto TV
- Identidad permanente: PY-NUEVO-2071. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..
- Fuente oficial: sin localizar.
- Sin ninguna URL registrada.
### 2249 — Telequince
- Identidad permanente: PY-NUEVO-2072. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://telequince.com/ — reference · Registro público de metadatos iptv-org/database (Telequince.py, nombre exacto). No comprobada directamente durante esta revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://tvonline.com.py/tv/telequince.html — provider · última consulta 2027-01-01T12:42:52+00:00; 0 HLS directos; Página registrada del directorio asociado a Wilohosting; candidato por identidad exacta, requiere revisión. No extraer reproductores externos.
- Sin ninguna URL registrada.
### 2250 — Tigo Sports
- Identidad permanente: PY-NUEVO-2073. Estado: **SIN SEÑAL**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Verificar procedencia oficial de los candidatos; después comprobar multimedia..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00
- https://iptv-org.github.io/iptv/index.m3u — catalog_reference
- https://www.tigosports.com.py/ — reference

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 4238 | stmv7.voxtvhd.com.br / 3d6d5df2102ce13e | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 2251 — Tigo Informativo
- Identidad permanente: PY-NUEVO-2075. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://worldtvchannels.com/country/py — reference
- Sin ninguna URL registrada.
### 2252 — UPE TV
- Identidad permanente: PY-NUEVO-2076. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://upe.edu.py/noticias_upe_tv.php — reference · Registro público de metadatos iptv-org/database (UPETV.py, nombre exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://web.upecde.edu.py/upe-tv-al-aire-en-tigo-tv-canal-47/ — reference · La universidad confirma emisión por Tigo TV; no confirma un HLS abierto. No extraer señales de la operadora.
- https://worldtvchannels.com/country/py — reference
- https://www.youtube.com/channel/UCgKmfpqE_t2avRHbWtSaraw — reference · Canal oficial de UPE TV en YouTube, no extraer HLS temporal.
- Sin ninguna URL registrada.
### 2253 — TV Chaqueña
- Identidad permanente: PY-NUEVO-2077. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://rcc.com.py/tv-envivo/ — reference · Segundo reproductor indicado como TV Chaqueña; confirmar identidad antes de alta.
- https://worldtvchannels.com/country/py — reference
- Sin ninguna URL registrada.
### 2254 — Katueté FM
- Identidad permanente: PY-NUEVO-2078. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://worldtvchannels.com/country/py — reference
- https://www.katuetefm.com.py/ — reference · Registro público de metadatos iptv-org/database (KatueteFM.py, nombre exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2255 — Radio Nacional del Paraguay
- Identidad permanente: PY-NUEVO-2079. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://worldtvchannels.com/country/py — reference
- https://www.radionacional.gov.py/ — reference · Registro público de metadatos iptv-org/database (RadioNacionaldelParaguay.py, nombre exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2256 — Palma TV
- Identidad permanente: PY-NUEVO-2080. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://worldtvchannels.com/country/py — reference
- https://www.palma.com.py/ — reference · Registro público de metadatos iptv-org/database (PalmaTV.py, nombre exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 2257 — Urbano Radio TV 96.5
- Identidad permanente: PY-NUEVO-2082. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://radiourbanofm965.wixsite.com/urbano — reference · Registro público de metadatos iptv-org/database (UrbanoRadioTV965.py, nombre exacto). Página consultada; identidad/emisión de TV precisa verificación adicional. No constituye autorización ni HLS validado; no comprobar automáticamente.
- https://worldtvchannels.com/country/py — reference
- Sin ninguna URL registrada.
### 2258 — RQP Paraguay
- Identidad permanente: PY-NUEVO-2083. Estado: **SIN SEÑAL**.
- Alternativas registradas: 0; visibles con URL real: 0.
- Próximo paso: Localizar una página oficial o un proveedor autorizado con HLS público..

**Fuentes y referencias:**
- https://worldtvchannels.com/country/py — reference
- https://www.rqp.com.py/ — reference · Registro público de metadatos iptv-org/database (RQPParaguay.py, nombre exacto). No accesible durante la revisión. No constituye autorización ni HLS validado; no comprobar automáticamente.
- Sin ninguna URL registrada.
### 28785 — Disney Channel Latin America
- Identidad permanente: PY-454ffb3e9e0757b3. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28824 | 45.185.163.75 / a20991590e5fc719 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28786 — Disney Jr. Latin America South
- Identidad permanente: PY-3a28df4ec0b85ba4. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28825 | 45.185.163.75 / 4e0ace05c5a09adb | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28787 — Disney Jr. Latin America South HD
- Identidad permanente: PY-73d936d9f8e01672. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28826 | bantel-cdn1.iptvperu.tv / c79ed98125013a48 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28788 — El Gourmet South
- Identidad permanente: PY-9eebe8430ffd2b50. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28827 | iptv.bitred.cl / 3eac4d9b698ac30a | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28789 — C5N
- Identidad permanente: PY-b6956235aaf8efad. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28828 | 200.50.155.180 / 028ce3403214873b | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28790 — ESPN 5 Latin America
- Identidad permanente: PY-ecc9175f22f1836a. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28829 | 181.78.12.119 / ee855715ac7a5a35 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28791 — AMC Latin America
- Identidad permanente: PY-25f7faff89a06449. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28830 | 138.121.15.230 / e4e184dbe8652570 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28792 — AMC Series Latin America
- Identidad permanente: PY-117c8ad8d30a2adf. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28831 | 45.171.64.30 / d9abfab23848c955 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28793 — Cartoon Network Latin America South Atlantic
- Identidad permanente: PY-76ca31e6ad61dc53. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28832 | 158.172.217.18 / 9f49d7457f9866f3 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28794 — Comedy Central Latin America
- Identidad permanente: PY-24e282e956c98ace. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28833 | 190.93.224.42 / d55adb50ac7298bc | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28795 — E&#33; Latin America
- Identidad permanente: PY-b210e56a70afb2e3. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28834 | bantel-cdn1.iptvperu.tv / ba971d6c72130f76 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28796 — ESPN 7 Latin America
- Identidad permanente: PY-f720f2ac9d747aab. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28835 | barinaslive1.boldmss.com / f8c6dc1447d4f4e9 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28797 — HGTV Latin America
- Identidad permanente: PY-773a26fdbd1c5b5a. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28836 | 38.87.224.19 / 9b2d0a3af3eb3c97 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28798 — Lifetime Latin America
- Identidad permanente: PY-f2d2cfae57905502. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28837 | 138.121.15.230 / dd9db35f9cc825af | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28799 — MTV Latin America
- Identidad permanente: PY-f7116199f2dea135. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28838 | 15.204.246.24 / eb768c6d767ec6d3 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28800 — TCM Latin America South
- Identidad permanente: PY-59fa899df59f6135. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28839 | 45.171.64.30 / 557a3caf3c6e5812 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28801 — Telemundo Internacional
- Identidad permanente: PY-903d580637f65d1e. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28840 | 138.121.15.230 / aa4d3572b5cbe387 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28802 — Tooncast
- Identidad permanente: PY-3a03e534a07f832b. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28841 | 45.184.109.10 / 2f47e68ea11c5c9b | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28803 — USA Network Latin America
- Identidad permanente: PY-9e6ad7efbd633169. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28842 | 138.121.15.230 / a877341677868fa4 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28804 — ESPN Latin America
- Identidad permanente: PY-3f4adec59ae523a5. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28843 | 360tv-live1.boldmss.com / ea98c5344cd20856 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28805 — ESPN 3 Latin America
- Identidad permanente: PY-95f76f5b20e894aa. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28844 | 360tv-live1.boldmss.com / c61fd747d866b868 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28806 — ESPN 4 Latin America
- Identidad permanente: PY-af73152845c30662. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28845 | 360tv-live1.boldmss.com / 27968d415719f558 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28807 — Animal Planet Latin America HD
- Identidad permanente: PY-6e9cb7b0598afac3. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28846 | cdnbarinas.tvzamora.com / 4b3f1b1a3712f58a | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28808 — ESPN 6 Latin America
- Identidad permanente: PY-29324e4521e64099. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28847 | 38.250.174.39 / 0db021d39cea90d5 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28809 — Hola&#33; TV Latin America
- Identidad permanente: PY-126f3e15de372cec. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28848 | streaming.onnethn.com / 210acc2a154289b2 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28810 — Disney Channel Latin America South
- Identidad permanente: PY-aec65dfe8d20d87b. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28849 | bantel-cdn1.iptvperu.tv / 5d4880e5a23ee5d1 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28811 — Discovery Home &amp; Health Latin America South
- Identidad permanente: PY-3d3632ffab2d5012. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28850 | 45.184.109.10 / 24279f7d98d45f74 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28812 — AXN Latin America South
- Identidad permanente: PY-f2dd40460f9f987d. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28851 | 45.184.109.10 / 8697447da76d967e | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28813 — Cartoon Network Latin America
- Identidad permanente: PY-a583d8393252f109. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28852 | bantel-cdn1.iptvperu.tv / e57d7d051fb664a9 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28814 — Cinecanal South
- Identidad permanente: PY-503073328ec721ba. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28853 | 45.184.109.10 / 2e3a73909631a8fa | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28815 — Discovery Channel Latin America South
- Identidad permanente: PY-285fd322bfec657b. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28854 | 45.184.109.10 / 0abf06c2e2f7363c | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28816 — FX Latin America South
- Identidad permanente: PY-1cdf86ebff682016. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28855 | bantel-cdn1.iptvperu.tv / 0ba24a3b647eb2a1 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28817 — History Latin America South
- Identidad permanente: PY-43e1f3f558c1e5cd. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28856 | 45.184.109.10 / 683c229f8830fef7 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28818 — Investigation Discovery Latin America South
- Identidad permanente: PY-566d8de4de6b1eb2. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28857 | 45.184.109.10 / b231c32c96332841 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28819 — Star Channel Latin America South
- Identidad permanente: PY-8e2f64e7dc2cf3f5. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28858 | 45.184.109.10 / ea75a9f0803a144b | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28820 — Studio Universal Latin America South
- Identidad permanente: PY-563fd23be700f6ba. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28859 | 45.184.109.10 / 01531ee44ac14037 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28821 — TNT Latin America South
- Identidad permanente: PY-63d79b93d8f8e00a. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28860 | bantel-cdn1.iptvperu.tv / 55abd2215fef8bb6 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28822 — TNT Series Latin America South
- Identidad permanente: PY-4edb10f7287411a8. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28861 | bantel-cdn1.iptvperu.tv / 7c355ea7d5aa1fb1 | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
### 28823 — Warner Channel South
- Identidad permanente: PY-628f6fd9411140a9. Estado: **Registro extranjero en revisión; no publicado**.
- Alternativas registradas: 1; visibles con URL real: 0.
- Próximo paso: Registro extranjero conservado; no es un canal paraguayo y requiere fuente autorizada antes de cualquier publicación internacional..

**Fuentes y referencias:**
- https://iptv-org.github.io/iptv/countries/py.m3u — catalog_reference · última consulta 2027-01-01T12:42:07+00:00

| Nº señal | Host / huella | Técnico | Samsung | Publicada | Última prueba | Diagnóstico / calidad | 14 días |
|---:|---|---|---|---|---|---|---|
| 28862 | 45.184.109.10 / 052ea85922dae13e | pending / por aprobar | sin prueba | no | sin prueba | Sin diagnóstico registrado | Sin datos suficientes (0 pruebas; 0 días) |
