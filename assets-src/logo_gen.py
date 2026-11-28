"""Redesenha o logo do salão em vetor (curvas), a partir da placa oval da fachada (Piazza Volta 17):
"ModaCapelli" em script de traço fino e "by Renata" pequeno, embaixo à direita.
Letra de base: Allura (OFL), um pouco mais em pé, como na placa. Gera logo.svg e marca.svg.
Uso: python3 assets-src/logo_gen.py (dentro de site/). Comparação: ../docs/logo-comparacao.png"""
import pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
HERE = pathlib.Path(__file__).resolve().parent
FONT = HERE.parent.parent / "docs" / "fonts" / "Allura-Regular.ttf"
f = TTFont(str(FONT)); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
kern = {}
if "kern" in f:
    for t in f["kern"].kernTables: kern.update(t.kernTable)
SKEW = -0.16  # endireita a inclinação (a placa é quase em pé)
XS = 0.86     # letras mais estreitas, como na placa
def path(text, size, x0, y0, track=0.0):
    s = size / upm; pen = SVGPathPen(gs, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip(".")); bp = BoundsPen(gs); x = x0; prev = None
    for ch in text:
        g = cmap[ord(ch)]
        if prev: x += kern.get((prev, g), 0) * s
        t = (s * XS, 0, SKEW * s, -s, x, y0)
        gs[g].draw(TransformPen(pen, t)); gs[g].draw(TransformPen(bp, t))
        x += f["hmtx"][g][0] * s * XS + track; prev = g
    return pen.getCommands(), bp.bounds
d1, b1 = path("ModaCapelli", 100, 0, 100, track=-3)
d2, b2 = path("by Renata", 34, 0, 0)
# "by Renata" embaixo, alinhado ao fim de "Capelli" (como na placa)
w2 = b2[2] - b2[0]; tx = b1[2] - w2 - 18 - b2[0]; ty = b1[3] + 4 - b2[1]
x0, y0 = min(b1[0], tx + b2[0]) - 4, b1[1] - 4; x1, y1 = b1[2] + 4, ty + b2[3] + 4
W, H = x1 - x0, y1 - y0
logo = (f'<svg class="logo-svg" viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-label="ModaCapelli by Renata">'
        f'<g transform="translate({-x0:.1f} {-y0:.1f})" fill="currentColor"><path d="{d1}"/>'
        f'<path transform="translate({tx:.1f} {ty:.1f})" d="{d2}"/></g></svg>')
(HERE / "logo.svg").write_text(logo, encoding="utf-8")
# marca: placa oval prateada com o "M" do logo
dm, bm = path("M", 70, 0, 0)
cx, cy = (bm[0] + bm[2]) / 2, (bm[1] + bm[3]) / 2
marca = ('<svg viewBox="0 0 100 100" aria-hidden="true"><ellipse cx="50" cy="50" rx="38" ry="48" fill="#e9e7e3" stroke="#5f6166" stroke-width="3"/>'
         f'<path fill="#2a2522" transform="translate({50 - cx:.1f} {52 - cy:.1f})" d="{dm}"/></svg>')
(HERE / "marca.svg").write_text(marca, encoding="utf-8")
print("logo.svg", len(logo) // 1024, "KB", f"{W:.0f}x{H:.0f}")
