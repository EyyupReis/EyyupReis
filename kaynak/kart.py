"""Proje kartı: python kart.py ekran.png simge.svg çıktı.svg"""
import sys, io, base64, re
from ortak import yol
from PIL import Image
ekran, simge, cikti = sys.argv[1:]
W, H = 1200, 430
im = Image.open(ekran).convert("RGB"); im = im.resize((1180, round(1180*im.height/im.width)), Image.LANCZOS)
b = io.BytesIO(); im.save(b, "JPEG", quality=88); b64 = base64.b64encode(b.getvalue()).decode()
ic = re.sub(r"<title>.*?</title>|<!--.*?-->", "", re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", open(simge).read(), flags=re.S), flags=re.S)
def y(m, boy, x, yy, renk, w=400, f="NotoSans"): return f'<path fill="{renk}" d="{yol(m, f, boy, x, yy, w)[0]}"/>'
p = [f'<g transform="translate(48 48) scale(.28)">{ic}</g>', y("MultiTool", 44, 138, 100, "#fff", 700),
     y("İndirme yöneticisi ve", 28, 48, 178, "#e6edf3"), y("çevrimdışı transkripsiyon.", 28, 48, 216, "#e6edf3"),
     y("16 bağlantıya kadar bölerek indirir, kaldığı yerden", 20, 48, 266, "#9198a1"),
     y("sürdürür. Ders kayıtlarını internete göndermeden", 20, 48, 294, "#9198a1"), y("yazıya döker.", 20, 48, 322, "#9198a1")]
x = 48
for ad, r in (("Python", "#79c0ff"), ("FastAPI", "#7ee787"), ("JavaScript", "#f2cc60"), ("Whisper", "#d2a8ff")):
    d, g, _ = yol(ad, "JetBrainsMono", 17, x+14, 379, 600)
    p.append(f'<rect x="{x}" y="356" width="{g+28:.0f}" height="34" rx="8" fill="{r}" fill-opacity=".1"/><path fill="{r}" d="{d}"/>'); x += g+38
ew = 740; eh = ew*im.height/im.width
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="MultiTool: indirme yöneticisi ve çevrimdışı transkripsiyon">
<title>MultiTool: indirme yöneticisi ve çevrimdışı transkripsiyon</title>
<defs><clipPath id="d"><rect width="{W}" height="{H}" rx="16"/></clipPath><clipPath id="r"><rect x="600" y="56" width="{ew}" height="{eh:.0f}" rx="12"/></clipPath></defs>
<g clip-path="url(#d)"><rect width="{W}" height="{H}" fill="#07090d"/>
<image x="600" y="56" width="{ew}" height="{eh:.0f}" clip-path="url(#r)" xlink:href="data:image/jpeg;base64,{b64}"/>
<rect x="600" y="56" width="{ew}" height="{eh:.0f}" rx="12" fill="none" stroke="#3d444d" stroke-width="1.5"/>{"".join(p)}</g>
<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="15.5" fill="none" stroke="#30363d" stroke-width="1.5"/></svg>'''
open(cikti, "w").write(svg); print(len(svg)//1024, "KB")
