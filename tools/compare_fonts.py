"""Measure two or more fonts the same way, per 1000 units of the em, for a side-by-side comparison.

    python3 tools/compare_fonts.py Name=FONT.ttf Name=FONT.ttf ...        prints a Markdown table

Everything is measured on shaped text (HarfBuzz) and on the outlines, so fonts with different glyph names compare."""
import sys

import pathops
import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

AR = ("أعلنت وزارة الاقتصاد أن الناتج المحلي الإجمالي حقق نموا ملحوظا خلال الربع الثالث من العام مدفوعا بارتفاع "
      "الصادرات غير النفطية وتوسع قطاعي الصناعة والخدمات اللوجستية")
EN = "The ministry said output grew strongly in the third quarter, helped by non-oil exports and by industry and logistics"


class F:
    def __init__(self, path):
        self.t = TTFont(path)
        self.upm = self.t['head'].unitsPerEm
        self.gs = self.t.getGlyphSet()
        self.order = self.t.getGlyphOrder()
        self.font = hb.Font(hb.Face(open(path, 'rb').read()))
        self.k = 1000.0 / self.upm

    def shape(self, text, feats=None):
        b = hb.Buffer()
        b.add_str(text)
        b.guess_segment_properties()
        hb.shape(self.font, b, feats or {})
        x, out = 0, []
        for i, p in zip(b.glyph_infos, b.glyph_positions):
            out.append((self.order[i.codepoint], x + p.x_offset, p.y_offset, p.x_advance, i.cluster))
            x += p.x_advance
        return out, x

    def path(self, text):
        """outline of the shaped text as one path, in font units"""
        from fontTools.pens.transformPen import TransformPen
        p = pathops.Path()
        gl, w = self.shape(text)
        for n, x, y, a, c in gl:
            pen = DecomposingRecordingPen(self.gs)
            self.gs[n].draw(pen)
            pen.replay(TransformPen(p.getPen(), (1, 0, 0, 1, x, y)))
        return p, w

    def bounds(self, text):
        p, w = self.path(text)
        b = p.bounds
        return [v * self.k for v in b]

    def slice(self, text, y0, y1):
        """total ink width of the shaped text between two heights (units of 1000)"""
        p, w = self.path(text)
        r = pathops.Path()
        rp = r.getPen()
        a, b = y0 / self.k, y1 / self.k
        rp.moveTo((-20000, a)); rp.lineTo((20000, a)); rp.lineTo((20000, b)); rp.lineTo((-20000, b)); rp.closePath()
        try:
            q = pathops.op(pathops.op(p, p, pathops.PathOp.UNION, fix_winding=True), r, pathops.PathOp.INTERSECTION, fix_winding=True)
        except Exception:
            return 0.0
        return abs(q.area) * self.k * self.k / (y1 - y0)

    def width(self, text):
        return self.shape(text)[1] * self.k

    def mark_gap(self):
        """distance between a fatha and the top of the tooth it stands on"""
        base = self.bounds('ب')
        gl, _ = self.shape('بَ')
        m = [g for g in gl if g[3] == 0]
        if not m:
            return float('nan')
        bp = BoundsPen(self.gs)
        self.gs[m[0][0]].draw(bp)
        tooth = self.bounds('بـ')[3]
        return (bp.bounds[1] + m[0][2]) * self.k - tooth


def measure(path):
    f = F(path)
    t = f.t
    m = {}
    m['alef height'] = f.bounds('ا')[3]
    m['loop of ص (joined)'] = f.bounds('صـ')[3]
    m['loop of م (joined)'] = f.bounds('مـ')[3]
    m['head of و'] = f.bounds('و')[3]
    m['tooth of ب (joined)'] = f.bounds('بـ')[3]
    m['bowl of ن, depth'] = f.bounds('ن')[1]
    m['tail of ر, depth'] = f.bounds('ر')[1]
    kb = f.bounds('ـ')
    m['baseline stroke'] = kb[3] - kb[1]
    ab = f.bounds('ا')
    m['alef stem'] = f.slice('ا', ab[1] + 0.4 * (ab[3] - ab[1]), ab[1] + 0.6 * (ab[3] - ab[1]))
    m['Arabic stroke contrast (stem / baseline)'] = m['alef stem'] / m['baseline stroke']
    db = f.bounds('.')
    m['Latin full stop, width'] = db[2] - db[0]
    m['Latin x-height'] = f.bounds('x')[3]
    m['Latin cap height'] = f.bounds('H')[3]
    m['Latin ascender (l)'] = f.bounds('l')[3]
    m['Latin descender (p)'] = f.bounds('p')[1]
    lb = f.bounds('l')
    m['Latin stem (l)'] = f.slice('l', 200, 400)
    m['Latin stem / Arabic baseline stroke'] = m['Latin stem (l)'] / m['baseline stroke']
    m['loop of ص / x-height'] = m['loop of ص (joined)'] / m['Latin x-height']
    m['alef / cap height'] = m['alef height'] / m['Latin cap height']
    m['space'] = f.width(' ')
    m['Arabic sentence, length (em)'] = f.width(AR) / 1000
    m['Latin sentence, length (em)'] = f.width(EN) / 1000
    m['average Arabic letter advance'] = f.width(AR.replace(' ', '')) / len([c for c in AR if c != ' '])
    m['fatha above a tooth, gap'] = f.mark_gap()
    m['line box: ascent'] = t['hhea'].ascent * f.k
    m['line box: descent'] = t['hhea'].descent * f.k
    m['line height (em)'] = (t['hhea'].ascent - t['hhea'].descent + t['hhea'].lineGap) / f.upm
    m['vowelled text: top (أَ لَّا)'] = max(f.bounds('أَ')[3], f.bounds('لَّا')[3])
    m['vowelled text: bottom (يٍ)'] = f.bounds('يٍ')[1]
    return m


if __name__ == '__main__':
    fonts = [a.split('=', 1) for a in sys.argv[1:]]
    ms = [(n, measure(p)) for n, p in fonts]
    print('| measure (per 1000 units) | ' + ' | '.join(n for n, _ in ms) + ' |')
    print('|---|' + '---:|' * len(ms))
    for k in ms[0][1]:
        print(f'| {k} | ' + ' | '.join((f'{m[k]:.2f}' if abs(m[k]) < 20 else f'{m[k]:.0f}') for _, m in ms) + ' |')
