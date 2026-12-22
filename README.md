# Mi-IPTV 3.0 — Estable
**22/12/2026 · Paraguay primero · Un enlace combinado, dos sistemas de mantenimiento**

## INSTALACIÓN (una sola vez)

1. En GitHub, Actions: si hay una ejecución antigua corriendo, deja que termine o cancélala antes de subir los archivos. No ejecutes versiones anteriores.
2. En la rama **main**, carpeta raíz del repositorio Mi-IPTV, sube y reemplaza exclusivamente estos cuatro archivos de este paquete:
   - `Actualizar.py`
   - `Motor_IPTV.py`
   - `Fuentes_Paraguay.json`
   - `README.md`
   No se debe reemplazar ni borrar Catalogo.json, Historial.csv o Paraguay.m3u.
3. En **main/.github/workflows/**, sube los tres YAML de la carpeta del paquete:
   - `actualizar.yml`
   - `buscar_paraguay.yml`
   - `static.yml`
   Los últimos dos reemplazan los automatismos antiguos por avisos sin escritura ni publicación. Solo actualizar.yml mantiene y publica. Conserva los demás archivos y ramas históricos.
4. Al instalar mediante un cambio de actualizar.yml en main, la primera ejecución se inicia automáticamente en modo activate si todavía no existe Estado_IPTV/. Si no se inicia, Actions → **Mi-IPTV 3.0 - mantenimiento estable** → Run workflow → Branch: main → modo: **activate**. El flujo crea un respaldo en una rama antes de escribir.
5. Settings → Pages debe conservar Source: **GitHub Actions** (ya utilizado por el proyecto). No cambies el enlace existente mientras termina la primera ejecución.

No necesitas subir los catálogos nuevos: se crean y se validan automáticamente a partir del Catalogo.json 2.x ya existente. La ejecución programada queda habilitada solo después de activar el nuevo estado. Si hay un error estructural, se mantiene el despliegue anterior.

## Enlaces de TV

- Combinado (el mismo que ya usas): https://arevalosfermin560-pixel.github.io/Mi-IPTV/Paraguay.m3u
- Solo Paraguay, liviano: https://arevalosfermin560-pixel.github.io/Mi-IPTV/Paraguay_Solo.m3u
- Solo internacional: https://arevalosfermin560-pixel.github.io/Mi-IPTV/Internacional.m3u
- Respaldo combinado RAW: https://raw.githubusercontent.com/arevalosfermin560-pixel/Mi-IPTV/refs/heads/main/Paraguay.m3u

Los dos enlaces separados existirán después de completar el primer despliegue de 3.0. Puedes conservar el combinado para uso habitual. Si el reproductor Samsung tiene problemas con miles de entradas, usa el nacional; ambas modalidades comparten las mismas señales revisadas. La lista combinada no se utiliza como origen de descubrimiento ni de reaprobación de señales.

## Arquitectura

```
Catalogo.json (original 2.x, respaldo de migración, no se reescribe)
Fuentes_Paraguay.json (fuentes, política, evidencia previa conservadora)
Actualizar.py (orquestador, guardias, validación y publicación)
Motor_IPTV.py (motor de catálogo, checker multimedia y generación)
Historial.csv (últimos 30 días de observaciones; acumulados en catálogos)
Estado_IPTV/
  Catalogo_Paraguay.json
  Catalogo_Internacional.json
  Paraguay_Solo.m3u
  Internacional.m3u
  Control.json
  Lista_Anterior.m3u (si cambió la publicación: última lista anterior)
Paraguay.m3u (combinado de las dos secciones verificadas)
.github/workflows/actualizar.yml (único escritor)
```

Los catálogos y listas de cada sección se mantienen de manera independiente. Si una sección falla durante el mantenimiento, se conserva su publicación previa y la sección sana puede seguir. Si la validación del conjunto falla, no se publica una lista incoherente. Los cambios simultáneos se serializan mediante concurrency de Actions; el push no es forzado. Un cambio manual concurrente hace fallar la transacción y el siguiente ciclo parte de main actualizado. El despliegue de Pages solo se prepara si cambió la versión o si no coincide con la publicada; si falla el despliegue, la URL anterior continúa sirviendo su última publicación exitosa y el próximo ciclo reintenta.

## Reglas definitivas

- 95% o más de las comprobaciones completadas para Paraguay. Internacional no puede superar floor(comprobaciones PY / 19), con tope 12 por ciclo. Si Paraguay no puede ser comprobado, no se utiliza el tiempo libre para probar cientos de internacionales.
- Comprobaciones programadas cada 20 min (minutos 07, 27, 47 UTC; pueden retrasarse en GitHub). Búsqueda de fuentes cada 6 h; 180 s de ventana nacional y una consulta internacional de máximo 10 s por cada 19 consultas nacionales acumuladas. Si se agota tiempo de una fuente, se pasa a las demás en el siguiente turno.
- Cada canal conserva identidad, grupo y números históricos. Los 30 group-title definidos se mantienen. No se renumera el catálogo; las señales nuevas reciben números libres reservando los del otro catálogo.
- Principal histórica confirmada en Samsung protegida frente a fallos del checker remoto. Una confirmación vieja tiene su propia categoría de diagnóstico, no se presenta como reciente; tras 7 días pide retest en artefacto opcional. Una alternativa más sana puede ocupar la principal si la anterior está degradada, sin borrar la histórica. Se conservan orden y números de alternativas existentes cuando sea viable.
- Una señal publicada que solo tenía confirmación automática se conserva durante hasta dos fallos consecutivos; al tercero deja de publicarse si no tiene confirmación Samsung protegida. Las identidades paraguayas permanecen y reciben una pantalla SIN SEÑAL si no tienen señal elegible. Si una fuente fue rechazada explícitamente en Samsung, queda para prueba local aunque el checker vuelva a dar OK.
- Solo enlaces nuevos aprobados (emisor oficial directo único o bloque previamente revisado), con dos comprobaciones multimedia consecutivas antes de publicar. Sin credenciales, tokens, modificación de referer, extracción de reproductores protegidos, DRM ni restricciones geográficas. Candidatos de directorios se registran para revisión sin convertir las páginas web en streams inventados. La lista de fuentes incluye las referencias de investigación, sin habilitar la redistribución de catálogos que la restringen.
- Checker propio con FFprobe/FFmpeg: pistas de audio/vídeo, resolución, códecs, muestra decodificada de 15 segundos, imagen negra/congelación y silencio prolongados. Preferencia H.264/AAC en alternativas. Repositorio distingue checker, confirmación Samsung, historial antiguo y espera. Un HTTP 200 o 206 no es prueba de reproducción.
- Se evita saturar un servidor caído: máximo una consulta concurrente por host durante comprobaciones y descanso por fallos de conexión repetidos, sin castigar todo un servidor por un 404 individual.
- No duplicados visibles por URL ni números, máximo 3 ESPN por identidad normalizada, no eventos deportivos temporales. Si una señal nueva compartiera URL con una identidad publicada en la otra sección, se retiene como conflicto y no desplaza el canal ya publicado.
- Bloqueo de caída masiva: nacional si pierde más de max(3, 15% de señales reales previas); internacional si pierde más de max(3, 3%). No se cuentan pantallas SIN SEÑAL como señales reales. Se acepta el diagnóstico si es estructuralmente coherente, pero queda la última lista publicada. Se vuelve a evaluar en próximos ciclos.
- Conservación de resultados de checker 30 días y estadísticas acumuladas. No se elimina ningún archivo histórico por automatización. EPG/logotipos cada 24 h cuando corresponda, con coincidencia exacta de IDs; si no hay datos fiables, no se inventan programas.
- Se mantienen las 30 categorías configuradas. Una categoría sin entradas disponibles no aparece en el reproductor. VOD queda pendiente.
- La automatización revisa fuentes registradas y nuevas entradas de catálogos públicos; no ejecuta una búsqueda global en Internet sin API. Los nuevos sitios pueden incorporarse actualizando Fuentes_Paraguay.json con identidad exacta y origen verificado.

## Operación normal y recuperación

No hacen falta más ejecuciones manuales.
- `maintain`: mismo mantenimiento programado.
- `preview`: no modifica archivos persistentes ni despliega.
- `pause`: pausa el mantenimiento futuro, conserva las listas.
- `restore`: recupera la última lista anterior estructuralmente válida, conserva el catálogo y pausa el mantenimiento para no sobrescribirla. Si se añadieron identidades PY desde el respaldo, se agregan como SIN SEÑAL. La lista anterior no garantiza reproducción actual.
- `republish`: vuelve a desplegar el estado validado sin hacer búsquedas ni comprobaciones.
- `activate`: instala o reactiva.
- Si hay un archivo dañado, inconsistencias de catálogo o modificación manual simultánea, el sistema no reimporta ni sobrescribe a ciegas. Recupera el commit anterior en GitHub o la rama de respaldo. No borres Estado_IPTV.

Informes descargables en el artefacto Revision-Mi-IPTV durante 7 días: Resumen.json, Revision.csv, Fuentes.json, el archivo Prueba_Samsung.m3u/CSV y Paraguay_Checker_OK.m3u. Pruebas locales son **opcionales**; no impiden instalar y usar el mantenimiento automático. Si se quiere informar una reproducción, subir Prueba_Samsung.csv con columnas numero, canal, url, estado_samsung, fecha; valores ok, failed, audio_only. Se relaciona por URL exacta y número, no por posición visible. Reporte_Checker.csv es evidencia externa y no reemplaza confirmación de TV. Se consumen informes después de una transacción coherente.

## Investigación y límites

Fuentes oficiales revisadas: Telefuturo, Latele, SNT, Trece, Unicanal, ABC TV, NPY, C9N, Canal Pro, A24 Paraguay, Paraguay TV y otras fuentes ya registradas. Muchas páginas enlazan un reproductor de navegador, no una URL M3U estable. Por ejemplo, Telefuturo y Latele muestran iframe; el catálogo de TDTChannels indica que NPY tiene reproducción web pero no M3U. El proveedor Wilohosting vincula TV Online Paraguay como directorio de sus clientes; sus páginas se tratan como referencias/candidatos y no se asume permiso de redistribución. DesdeParaguay restringe redistribución masiva sin consentimiento. No se activa su extracción. La ficha de GEN y el registro CONATEL son referencias, no streams.

Referencias:
- https://www.telefuturo.com.py/envivo
- https://www.latele.com.py/en-vivo
- https://www.snt.com.py/envivo/
- https://www.abc.com.py/tv/
- https://www.canalpro.com.py/en-vivo
- https://a24.com.py/en-vivo/
- https://www.tdtchannels.com/catalogo/television/NoticiasNPYParaguay/
- https://wilohosting.com.py/
- https://tvonline.com.py/
- https://www.desdeparaguay.com/politica/
- https://www.tdtchannels.com/aviso-legal/
- https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency
- https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

GitHub Pages sirve los archivos M3U y pantallas MP4 (8 segundos, no son emisiones reales; el reproductor puede terminar el vídeo). No aloja/retransmite las señales de TV externas ni garantiza su disponibilidad. Los emisores pueden cambiar URL, bloquear ubicaciones, cambiar códecs o apagar servidores; una imagen de espera es justamente un pendiente y no se presenta como canal recuperado. La reproducción Samsung solo puede confirmarse desde ese dispositivo. Cielo/otros checkers y GitHub pueden tener resultados distintos por conectividad, códecs o CORS. No se depende de la interfaz de esos servicios ni se promete que tengan API.

## Pruebas previas realizadas

Sobre el respaldo main del usuario y el informe de vista previa del 22/12/2026:
- Conservados 13.771 registros de canal (168 nacionales) y 14.897 enlaces registrados con sus números.
- 4.628 entradas combinadas: 171 nacionales, 4.457 internacionales. La lista nacional incluye alternativas y pantallas. En la simulación: 51 identidades nacionales con enlace, 117 pendientes; 0 verificaciones recientes de Samsung, 19 señales publicadas que pasaron checker sin confirmación reciente y 35 históricas/en gracia.
- Comparada la sección internacional byte a byte con las entradas previas: misma URL, grupo y número.
- Simulaciones de activación, pausa, restauración y fallo internacional: sin arrastre hacia Paraguay. Cuota simulada 114 nacionales -> máximo 6 internacionales.
- Generación local de 117 pantallas MP4 y comprobación de códecs H.264/AAC; verificación de los tres archivos M3U preparados para Pages.
- Prueba estructural automática selftest en cada ejecución. Son validaciones locales y simuladas, no verificación nueva en vivo de los emisores ni un despliegue ejecutado en tu cuenta GitHub.

## Recuperación nacional y fichas técnicas (22/12/2026)

- [Fichas técnicas permanentes](Estado_IPTV/Fichas_Paraguay.md): informe actualizado después de cada ciclo validado, con identidad y número, estado realmente publicado, fuentes y referencias, diagnóstico de cada señal, prueba Samsung y próximo paso. No contiene URLs de señales candidatas ni credenciales.
- El catálogo nacional consulta además la lista específica de Paraguay de [Nexonic](https://nexonic-technologies.github.io/nexonic-iptv/playlists/). La evidencia [por canal](https://github.com/nexonic-technologies/nexonic-iptv/blob/main/data/approved/auto/py.yaml) y las páginas oficiales permiten verificar la procedencia. Una coincidencia por dominio de emisor explícitamente documentado permite realizar pruebas, no publicar directamente. Los demás enlaces permanecen por revisar.
- Las señales nuevas necesitan dos controles exitosos; el segundo decodifica 60 segundos de imagen y audio antes de promocionar cuando todavía no se publicaron y no existe confirmación Samsung. No se revive una señal rechazada en Samsung sin nueva confirmación local.
- Los errores DNS/HTTP 404 persistentes (al menos 10 fallos) se vuelven a comprobar cada seis horas en lugar de saturar servidores; las nuevas URL y los canales prioritarios tienen preferencia. No se descarta ninguna identidad.
- Estadísticas diarias por señal durante 30 días, porcentaje de éxito en 14 días cuando existen al menos tres muestras en dos días; no confundir indicador técnico con disponibilidad real en el televisor.
- Si una página ofrece únicamente iframe externo, YouTube, distribución por operador o una señal protegida, se registra como referencia y no se convierte en un HLS inventado o extraído de una sesión. Para TV Samsung se necesita un stream público compatible o una alternativa autorizada.

Referencias de arquitectura: [IPTV-org: flujo automatizado](https://github.com/iptv-org/iptv/blob/master/docs/workflows.md), [Nexonic: verificación](https://github.com/nexonic-technologies/nexonic-iptv/blob/main/docs/VERIFICATION.md). El sistema de Mi-IPTV mantiene la lista y sus números en caso de fallo, a diferencia de catálogos que solo muestran emisiones aprobadas.

**Corrección de origen:** las listas por país de terceros pueden incluir cadenas internacionales solo por emitirse en Paraguay. Se filtran los nuevos candidatos con identificador de origen ajeno a Paraguay. Los registros autogenerados inequívocamente extranjeros que nunca tuvieron una señal aprobada ni publicada se conservan completos, con los mismos números, pero se ocultan sus marcadores de espera (no son emisoras nacionales). No se elimina ni cambia el grupo de ningún registro histórico; ninguna señal publicada o probada en Samsung queda afectada por esta corrección.
