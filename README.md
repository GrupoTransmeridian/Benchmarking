# Benchmark de redes · Grupo Transmeridian

Panel del benchmark semanal de redes sociales de la competencia (16 empresas en LinkedIn, Facebook e Instagram): historial por semana, posts con enlace, seguidores, frecuencia y el Excel de cada semana.

Se publica en https://grupotransmeridian.github.io/Benchmarking/ y pide la misma contraseña que el Generador de vacantes (StatiCrypt, mismo salt, «Recordar en este equipo» 30 días).

## Cómo se pide un bench
En la página, «Nuevo bench» abre el proyecto de GT en Claude (app de escritorio) con la instrucción lista; Claude sigue `INSTRUCCIONES.md`.

## Cómo se actualiza
- Cada bench es un archivo `data/benches/AAAA-MM-DD_AAAA-MM-DD.json` con el período, los seguidores por cuenta (`cuentas`) y los posts (`posts`).
- El Excel de la semana va en `excels/` y se enlaza desde el campo `excel` del bench.
- Al hacer push a `main`, el workflow `.github/workflows/deploy.yml` arma la página (`tools/build.py` mete los datos dentro de `tools/template.html`), la cifra con StatiCrypt usando el secreto `STATICRYPT_PASSWORD` y la publica en GitHub Pages.

## Configuración (una sola vez)
1. *Settings → Secrets and variables → Actions*: secreto `STATICRYPT_PASSWORD` con la contraseña del grupo.
2. *Settings → Pages → Source*: **GitHub Actions**.

La contraseña no se guarda en este repositorio. Ojo: el repo es público, así que los archivos de `data/` y `excels/` se pueden ver en GitHub; la página publicada sí está cifrada.

La tipografía PP Formula no se incluye por licencia: se usa si está instalada; si no, Archivo.
