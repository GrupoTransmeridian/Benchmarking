# Instrucciones para Claude: correr un bench

Los pedidos llegan como *issues* de este repo con título `Bench AAAA-MM-DD al AAAA-MM-DD` (los crea el botón «Pedir bench» de la página). Al terminar, comenta el resumen en el issue y ciérralo.

Juan (marketing de Grupo Transmeridian) pide un bench con un mensaje como:
«Corre el bench RRSS del AAAA-MM-DD al AAAA-MM-DD siguiendo INSTRUCCIONES.md de GrupoTransmeridian/Benchmarking».
El bench **solo recopila**: todos los posts de las 16 empresas en el período, sin filtrar por criterio, y sus seguidores.

## 1. Preparar
- Adjunta el repo `GrupoTransmeridian/Benchmarking` con permiso de escritura y clónalo.
- Cuentas y URLs: `data/cuentas.json` (`urls[EMPRESA][RED]`).
- Usa **Claude in Chrome** (el Chrome de Juan, ya con sesión en LinkedIn, Facebook e Instagram). Si pide elegir navegador: Browser 2 (Windows), deviceId `f79f4b4d-9206-4ef2-a657-7396a8053538`. Abre una pestaña propia y ciérrala al final. **No uses Apify** salvo que Juan lo pida (y solo extractores oficiales o gratuitos).

## 2. Recopilar
Para cada cuenta navega a su URL y ejecuta con `javascript_tool` el script de su red, anteponiendo `const DESDE='AAAA-MM-DD',HASTA='AAAA-MM-DD';` (mejor en `browser_batch`, 3-4 cuentas por lote). La salida se corta a ~1000 caracteres: si hay muchos posts, vuelve a leer `window.__R` (LinkedIn) o `window.__fb` (Facebook) por partes.

| Red | URL | Script | Qué devuelve |
|---|---|---|---|
| LinkedIn | url + `posts/?feedView=all` | `tools/scripts/linkedin.js` | seguidores (redondeados) y `fecha|activityId|banderas|texto|reacciones/comentarios/compartidos`. Enlace: `https://www.linkedin.com/feed/update/urn:li:activity:<id>/`. Un mismo id repetido = un post. RP = repost, DOC = carrusel PDF, VID = video |
| Facebook | url | `tools/scripts/facebook.js` | seguidores (redondeados) y `fecha hora|banderas|enlace relativo a facebook.com|texto`. `ALL:` debe llegar a fechas anteriores a DESDE |
| Instagram | url | `tools/scripts/instagram.js` | seguidores exactos y posts con fecha decodificada del shortcode. Enlace: `https://www.instagram.com` + href |

Si un resultado es sospechoso (p. ej. 0 posts en Maersk), reintenta una vez; si sigue fallando, anótalo en `nota`.

## 3. Guardar
Crea `data/benches/<DESDE>_<HASTA>.json`:
```json
{"desde":"AAAA-MM-DD","hasta":"AAAA-MM-DD","creado":"ISO","fuente":"Claude en Chrome","total":0,"nota":"",
 "cuentas":[{"e":"RANSA","r":"LINKEDIN","seg":336000,"exacto":false}],
 "posts":[{"e":"RANSA","r":"LINKEDIN","f":"AAAA-MM-DD","t":"Título corto en español","fmt":"Imagen","url":"https://…","rx":71,"cm":1,"sh":12,"dest":false}]}
```
- `cuentas`: una entrada por cada empresa y red de `data/cuentas.json`, aunque tenga 0 posts. `seg` como número (`"2,7 M"`→2700000, `"336 mil"`→336000, `"3,3 mill."`→3300000). `exacto: true` solo en Instagram.
- `posts`: `t` = título corto (máx. ~60 caracteres) que resuma el post. `fmt`: Imagen, Carrusel, Carrusel PDF, Video, Reel, Encuesta, Texto/enlace, Repost o Artículo. `rx/cm/sh` solo si los obtuviste. `dest: true` solo en 2-4 posts que sean buena referencia de contenido de valor para GT.
- Genera el Excel: `python tools/excel.py data/benches/<DESDE>_<HASTA>.json` y añade al JSON `"excel":"excels/…xlsx","excelNombre":"Bench RRSS GT · …"`.
- `python tools/build.py` para regenerar `index.html` con los datos.
- Commit (incluye `index.html`) y push a `main`. GitHub Pages la publica en https://grupotransmeridian.github.io/Benchmarking/ en uno o dos minutos.

## 4. Responder a Juan
En 2-3 líneas: período, total de posts, empresa más activa, cuentas que no se pudieron revisar y el link de la página. Adjunta el Excel.
