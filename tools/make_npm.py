"""An npm package of the web fonts (woff2 and one CSS file per family), for `npm pack` / `npm publish`.
    python3 tools/make_npm.py [OUTDIR]        writes OUTDIR/package (default build/npm)"""
import json, os, re, shutil, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'build', 'npm'), 'package')
VER = '.'.join(re.findall(r'VERSION = \((\d+), (\d+)\)', open(os.path.join(ROOT, 'src', 'retrofont', 'ufo.py')).read())[0]) + '.0'
W = {'Light': 300, 'Regular': 400, 'Medium': 500, 'SemiBold': 600, 'Bold': 700, 'ExtraBold': 800, 'Black': 900}
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(os.path.join(OUT, 'files'))
fams = {}
src = os.path.join(ROOT, 'dist', 'woff2')
for f in sorted(os.listdir(src)):
    m = re.match(r'(Suhar[A-Za-z]*)-([A-Za-z]+)\.woff2$', f)
    if not m or 'Nerd' in f:
        continue
    ps, sn = m.groups()
    it = sn.endswith('Italic')
    wn = sn[:-6] if it else sn
    wn = wn or 'Regular'
    if wn not in W:
        continue
    shutil.copy(os.path.join(src, f), os.path.join(OUT, 'files', f))
    fam = re.sub(r'(?<!^)([A-Z])', r' \1', ps)
    fams.setdefault((fam, ps), []).append((W[wn], it, f))
for f in sorted(os.listdir(os.path.join(ROOT, 'dist', 'variable'))):
    if f.endswith('.woff2'):
        shutil.copy(os.path.join(ROOT, 'dist', 'variable', f), os.path.join(OUT, 'files', f))
css_all = []
for (fam, ps), faces in sorted(fams.items()):
    css = ''.join(f"@font-face{{font-family:\"{fam}\";src:url(\"./files/{f}\") format(\"woff2\");font-weight:{w};font-style:{'italic' if it else 'normal'};font-display:swap}}\n"
                  for w, it, f in sorted(faces))
    name = ps.lower().replace('suhar', 'suhar-').rstrip('-') + '.css'
    open(os.path.join(OUT, name), 'w').write(css)
    css_all.append(name)
open(os.path.join(OUT, 'index.css'), 'w').write(''.join(f'@import "./{n}";\n' for n in css_all))

# Split web fonts for Suhar and Suhar Sahafa: one small file per script, tied together with unicode-range, so a page
# downloads only the scripts it shows.
from fontTools import subset
from fontTools.ttLib import TTFont
SPLITS = [('arabic', [(0x600, 0x6FF), (0x750, 0x77F), (0x8A0, 0x8FF), (0xFB50, 0xFDFF), (0xFE70, 0xFEFF), (0x200C, 0x200F), (0x20, 0x20), (0xA0, 0xA0)]),
          ('latin', [(0x20, 0x7E), (0xA0, 0xFF), (0x2010, 0x2027), (0x2030, 0x203A), (0x20AC, 0x20AC), (0x2122, 0x2122), (0x2212, 0x2212)]),
          ('latin-ext', [(0x100, 0x24F), (0x1E00, 0x1EFF), (0x2C6, 0x2DD), (0x300, 0x36F)]),
          ('cyrillic', [(0x400, 0x52F)]), ('greek', [(0x370, 0x3FF)]), ('hebrew', [(0x590, 0x5FF), (0xFB1D, 0xFB4F)])]
os.makedirs(os.path.join(OUT, 'split'))
for (fam, ps), faces in sorted(fams.items()):
    if ps not in ('Suhar', 'SuharSahafa'):
        continue
    css = ''
    for w, it, f in sorted(faces):
        if w not in (400, 700):
            continue
        for name, ranges in SPLITS:
            ft = TTFont(os.path.join(src, f))
            cps = [c for c in ft.getBestCmap() if any(a_ <= c <= b_ for a_, b_ in ranges)]
            if len(cps) < 5:
                continue
            o = subset.Options()
            o.layout_features = ['ccmp', 'locl', 'init', 'medi', 'fina', 'rlig', 'liga', 'calt', 'kern', 'mark', 'mkmk', 'curs', 'dist', 'tnum', 'pnum', 'ss08', 'ss09', 'ss10']
            o.flavor = 'woff2'
            o.name_IDs = [1, 2, 4, 6]
            sb = subset.Subsetter(o)
            sb.populate(unicodes=cps)
            sb.subset(ft)
            ft.flavor = 'woff2'
            fn = f[:-6] + '-' + name + '.woff2'
            ft.save(os.path.join(OUT, 'split', fn))
            rng = ','.join(f'U+{a_:04X}' if a_ == b_ else f'U+{a_:04X}-{b_:04X}' for a_, b_ in ranges)
            css += (f"@font-face{{font-family:\"{fam}\";src:url(\"./split/{fn}\") format(\"woff2\");font-weight:{w};"
                    f"font-style:{'italic' if it else 'normal'};font-display:swap;unicode-range:{rng}}}\n")
    open(os.path.join(OUT, ps.lower().replace('suhar', 'suhar-').rstrip('-') + '-split.css'), 'w').write(css)
for f in ('OFL.txt', 'CHANGELOG.md'):
    if os.path.exists(os.path.join(ROOT, f)):
        shutil.copy(os.path.join(ROOT, f), OUT)
open(os.path.join(OUT, 'README.md'), 'w').write(
    "# Suhar web fonts\n\nSuhar, a typeface family for Arabic and Latin by Sultan Al Isaiee (www.foxoman.net), as woff2 files with one CSS file per family.\n\n"
    "```js\nimport \"@foxoman/suhar/suhar.css\";          // Suhar\nimport \"@foxoman/suhar/suhar-sahafa.css\";   // Suhar Sahafa\n```\n\n"
    "```css\nbody { font-family: \"Suhar\", sans-serif; }\n```\n\nCSS files: " + ', '.join(f'`{n}`' for n in css_all) +
    ". The variable fonts are in `files/` as well. `suhar-split.css` and `suhar-sahafa-split.css` load Regular and Bold as one small file per script (Arabic, Latin, extended Latin, Cyrillic, Greek, Hebrew), chosen by the browser with `unicode-range`.\n\nLicence: SIL Open Font License 1.1 (`OFL.txt`).\n")
json.dump({'name': '@foxoman/suhar', 'version': VER, 'description': 'Suhar: a typeface family for Arabic and Latin (web fonts)',
           'keywords': ['font', 'arabic', 'naskh', 'typeface', 'woff2', 'suhar'], 'author': 'Sultan Al Isaiee (https://www.foxoman.net)',
           'license': 'OFL-1.1', 'style': 'index.css', 'files': ['files', 'split', '*.css', 'OFL.txt', 'CHANGELOG.md', 'README.md'], 'publishConfig': {'access': 'public'}},
          open(os.path.join(OUT, 'package.json'), 'w'), indent=2)
print(OUT, len(css_all), 'families', len(os.listdir(os.path.join(OUT, 'files'))), 'files', VER)
