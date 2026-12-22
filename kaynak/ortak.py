"""Yazıyı fonttan bağımsız SVG yoluna çevirir (HarfBuzz ile doğru şekillendirme)."""
import glob, os, functools
import uharfbuzz as hb
from fontTools.ttLib import TTFont
KOK = os.path.dirname(os.path.abspath(__file__))
NOTO = "/usr/share/fonts/noto"

@functools.lru_cache(None)
def font(ad, wght=700):
    yol = f"{KOK}/fontlar/{ad}.ttf"
    if not os.path.exists(yol):
        yol = next((f"{NOTO}/{ad}-{s}.ttf" for s in (("Bold", "Regular") if wght >= 600 else ("Regular",))
                    if os.path.exists(f"{NOTO}/{ad}-{s}.ttf")), None)
        assert yol, ad
    face = hb.Face(hb.Blob.from_file_path(yol))
    f = hb.Font(face)
    if "fontlar" in yol: f.set_variations({"wght": wght})
    return f, face.upem

def yol(metin, ad="NotoSans", boy=30, x=0, y=0, wght=700, aralik=0, orta=False):
    """(svg path, genişlik, (x0,y0,x1,y1)) döndürür; eksik karakterde hata verir."""
    f, upem = font(ad, wght)
    b = hb.Buffer(); b.add_str(metin); b.guess_segment_properties(); hb.shape(f, b)
    s = boy / upem
    gen = sum(p.x_advance * s + aralik for p in b.glyph_positions) - aralik
    if orta: x -= gen / 2
    d, xs, ys, px = [], [], [], x
    def P(a, c):
        X, Y = px + (p.x_offset + a) * s, y - (p.y_offset + c) * s
        xs.append(X); ys.append(Y)
        return f"{X:.1f} {Y:.1f}"
    fn = hb.DrawFuncs()
    fn.set_move_to_func(lambda a, c, _: d.append("M" + P(a, c)))
    fn.set_line_to_func(lambda a, c, _: d.append("L" + P(a, c)))
    fn.set_quadratic_to_func(lambda a, c, e, g, _: d.append("Q" + P(a, c) + " " + P(e, g)))
    fn.set_cubic_to_func(lambda a, c, e, g, h, i, _: d.append("C" + P(a, c) + " " + P(e, g) + " " + P(h, i)))
    fn.set_close_path_func(lambda _: d.append("Z"))
    for g, p in zip(b.glyph_infos, b.glyph_positions):
        assert g.codepoint != 0, f"{ad} fontunda eksik karakter: {metin!r}"
        f.draw_glyph(g.codepoint, fn, None)
        px += p.x_advance * s + aralik
    return "".join(d), gen, (min(xs, default=x), min(ys, default=y), max(xs, default=x), max(ys, default=y))
