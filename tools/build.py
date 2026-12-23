"""Arma index.html (raíz del repo, publicado por GitHub Pages) con los datos de data/benches/*.json dentro de la página."""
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
open(os.path.join(R, 'index.html'), 'w', encoding='utf-8').write(html)
open(os.path.join(R, '.nojekyll'), 'w').close()
print(len(benches), 'benchs ·', sum(len(b.get('posts', [])) for b in benches), 'posts ·', upd)
