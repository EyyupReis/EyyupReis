"""Profil fotoğrafı: kod karakterlerinden örülmüş E + imleç. python avatar.py çıktı.png"""
import sys, io, random
from ortak import yol
from PIL import Image
import cairosvg
R = random.Random(7); N = 1000
KOD = "&/(%+{}[]<>=;:#$@!?*01xfA7E9|~^"
RENK = ["#ff7b72", "#ffa657", "#f2cc60", "#7ee787", "#56d4dd", "#79c0ff", "#d2a8ff", "#ff9bce"]
_, _, k = yol("E", "NotoSans", 700, wght=800)
gx, imlec = 60, 92
top = (k[2]-k[0]) + gx + imlec
x0 = (N-top)/2; y0 = (N-(k[3]-k[1]))/2
e, _, kk = yol("E", "NotoSans", 700, x0-k[0], y0-k[1], wght=800)
cx = kk[2]+gx
harf = f'<path d="{e}"/>'
m = Image.open(io.BytesIO(cairosvg.svg2png(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N} {N}" width="{N}" height="{N}">{harf}</svg>'.encode()))).split()[3]
CW, CH = 33, 45
ic, dis = [], []
for r in range(-1, N//CH+2):
    for c in range(-1, N//CW+2):
        x, y = kk[0]+3+(c-round(kk[0]/CW))*CW, kk[1]+2+(r-round(kk[1]/CH))*CH
        kutu = [int(max(0, min(N-1, v))) for v in (x, y, x+CW, y+CH)]
        dolu = kutu[2] > kutu[0] and kutu[3] > kutu[1] and sum(m.crop(kutu).get_flattened_data())/255/((kutu[2]-kutu[0])*(kutu[3]-kutu[1])) > .05
        d = yol(R.choice(KOD), "JetBrainsMono", 50, x, y+38, 800)[0]
        if dolu:
            ic.append(f'<path d="{d}" fill="{R.choice(["#ffffff","#ffffff","#e6edf3","#aeb7c1"])}"/>')
        elif not (cx-26 < x+CW/2 < cx+imlec+26 and kk[1]-20 < y+CH/2 < kk[3]+20):
            renk = R.random() < .10
            dis.append(f'<path d="{d}" fill="{R.choice(RENK) if renk else "#8b949e"}" opacity="{.75 if renk else R.choice([.07,.11,.16])}"/>')
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N} {N}" width="{N}" height="{N}"><defs><clipPath id="e">{harf}</clipPath></defs>
<rect width="{N}" height="{N}" fill="#07090d"/>{"".join(dis)}
<path d="{e}" fill="#07090d" stroke="#07090d" stroke-width="34"/><path d="{e}" fill="#737c87"/><g clip-path="url(#e)">{"".join(ic)}</g>
<path d="{e}" fill="none" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>
<rect x="{cx}" y="{kk[1]}" width="{imlec}" height="{kk[3]-kk[1]}" fill="#7ee787"/></svg>'''
cairosvg.svg2png(svg.encode(), write_to=sys.argv[1], output_width=1000)
Image.open(sys.argv[1]).convert("RGB").save(sys.argv[1])
