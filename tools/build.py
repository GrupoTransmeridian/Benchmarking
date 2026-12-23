"""Arma dist/index.html con los datos de data/benches/*.json dentro de la página.
Luego el workflow la cifra con StatiCrypt (misma contraseña y salt que Postulaciones)."""
import json, glob, os, shutil, datetime as dt
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
benches = []
for f in sorted(glob.glob(os.path.join(R, 'data', 'benches', '*.json'))):
    b = json.load(open(f, encoding='utf-8'))
    b['id'] = os.path.basename(f)[:-5]
    benches.append(b)
upd = dt.datetime.now(dt.timezone(dt.timedelta(hours=-5))).strftime('%d/%m/%Y %H:%M')
data = 'window.BENCH_DATA=' + json.dumps(benches, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c') + ';window.BENCH_UPDATED=' + json.dumps(upd) + ';'
html = open(os.path.join(R, 'tools', 'template.html'), encoding='utf-8').read()
html = html.replace('<script src="data.js"></script>', '<script>' + data + '</script>')
out = os.path.join(R, 'dist')
shutil.rmtree(out, ignore_errors=True)
os.makedirs(out)
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(html)
for d in ('assets', 'excels'):
    if os.path.isdir(os.path.join(R, d)):
        shutil.copytree(os.path.join(R, d), os.path.join(out, d))
open(os.path.join(out, '.nojekyll'), 'w').close()
print(len(benches), 'benchs ·', sum(len(b.get('posts', [])) for b in benches), 'posts ·', upd)
