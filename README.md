# Benchmark de redes · Grupo Transmeridian

Panel del benchmark semanal de redes sociales de la competencia (16 empresas en LinkedIn, Facebook e Instagram): historial por semana, posts con enlace, seguidores, frecuencia y el Excel de cada semana.

Se publica en https://grupotransmeridian.github.io/Benchmarking/.

## Cómo se pide un bench
En la página, «Nuevo bench» abre el proyecto de GT en Claude (app de escritorio) con la instrucción lista; Claude sigue `INSTRUCCIONES.md`.

## Cómo se actualiza
- Cada bench es un archivo `data/benches/AAAA-MM-DD_AAAA-MM-DD.json` con el período, los seguidores por cuenta (`cuentas`) y los posts (`posts`).
- El Excel de la semana va en `excels/` y se enlaza desde el campo `excel` del bench.
- `python tools/build.py` arma `index.html` con los datos dentro; al hacer push a `main`, GitHub Pages (Deploy from a branch, raíz de `main`) la publica.

La tipografía PP Formula no se incluye por licencia: se usa si está instalada; si no, Archivo.
