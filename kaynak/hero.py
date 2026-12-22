"""Profil açılış animasyonu: python hero.py <çıktı.svg>"""
import random, sys, io
from ortak import yol
from diller import DILLER
from PIL import Image, ImageDraw
import cairosvg
W, H, T = 1200, 540, 32.0
R = random.Random(41)
KOD = "&/(%+{}[]<>=;:#$@!?*01xfA7E9_|~^)"
GRI = ["#ffffff", "#e6edf3", "#b7bfc8", "#868e98"]
RENK = ["#ff7b72", "#ffa657", "#f2cc60", "#7ee787", "#56d4dd", "#79c0ff", "#d2a8ff", "#ff9bce"]
CW, CH = 10.2, 14.0

# --- isim
_, g0, _ = yol("Eyyüp Babat", boy=100, wght=800, aralik=1)
BOY = 100 * 900 / g0
ad, _, (bx0, by0, bx1, by1) = yol("Eyyüp Babat", boy=BOY, x=W/2, y=0, orta=True, aralik=1)
kay = H/2 - (by0 + by1)/2
ad, _, (bx0, by0, bx1, by1) = yol("Eyyüp Babat", boy=BOY, x=W/2, y=kay, orta=True, aralik=1)
png = cairosvg.svg2png(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><path d="{ad}"/></svg>'.encode())
maske = Image.open(io.BytesIO(png)).split()[3]
hucre = []
y = by0 - 2
while y < by1 + 2:
    x = bx0 - 2
    while x < bx1 + 2:
        k = maske.crop((int(x), int(y), int(x+CW), int(y+CH)))
        o = sum(k.get_flattened_data()) / 255 / (k.width*k.height)
        if o > .04: hucre.append((x, y, o))
        x += CW
    y += CH
defs = "".join(f'<path id="k{i}" d="{yol(c, "JetBrainsMono", 16.5, 0, 12.2, 800)[0]}"/>' for i, c in enumerate(KOD))
def kar(x, y): return f'<use href="#k{R.randrange(len(KOD))}" x="{x:.0f}" y="{y:.0f}"/>'
def renkli(liste):
    """hücreleri gri tonlara göre toplar"""
    b = {}
    for x, y in liste: b.setdefault(R.choices(GRI, [5, 5, 3, 1])[0], []).append(kar(x, y))
    return "".join(f'<g fill="{r}">{"".join(v)}</g>' for r, v in b.items())

css, govde = [], []
def pc(t): return f"{max(0, min(100, t/T*100)):.3f}%"
def adim(isim, noktalar, ek="step-end"):
    """noktalar: [(saniye, özellikler)]"""
    css.append(f"@keyframes {isim}{{" + "".join(f"{pc(t)}{{{o}}}" for t, o in noktalar) + "}")
    css.append(f".{isim}{{animation:{isim} {T:g}s {ek} infinite}}")
def ac_kapa(araliklar):
    n = [(0, "opacity:0")]
    for a, b, o in araliklar: n += [(a, f"opacity:{o}"), (b, "opacity:0")]
    return n + [(T, "opacity:0")]

# --- boş ekranda tek tük beliren semboller
for i in range(10):
    c = [(R.uniform(30, W-40), R.uniform(24, H-36)) for _ in range(9)]
    t = .15 + i*.17
    ar = [(t, t+.5, .5), (t+.75, t+1.1, .3)]
    ar += [(T-1.4+i*.09, T-1.1+i*.09, .4)]
    adim(f"s{i}", ac_kapa(sorted(ar)))
    govde.append(f'<g class="s{i} gz" fill="#868e98">' + "".join(kar(*p) for p in c) + "</g>")

# --- 1. geçiş: bozuk isim (satırlar kaymış, hücreler eksik / savrulmuş)
satir = {}
gruplar = [[] for _ in range(12)]
for x, y, o in hucre:
    if o < .3: continue
    r = R.random()
    if r < .13: continue
    dx = satir.setdefault(y, R.choice([0, 0, 0, -1, 1, -2, 2.5]) * CW)
    dy = 0
    if r > .9: dx += R.uniform(-60, 60); dy = R.uniform(-55, 55)
    gruplar[R.randrange(12)].append((x+dx, y+dy))
for i, g in enumerate(gruplar):
    a = .9 + i*.085
    n = [(0, "opacity:0;transform:none"), (a, "opacity:.45"), (a+.12, "opacity:0"), (a+.24, "opacity:1;transform:none")]
    for t in (2.45, 2.75, 3.0):
        n += [(t+R.uniform(0, .1), f"opacity:{R.choice([.3, 1, 1])};transform:translate({R.choice([-22,-10,0,10,22])}px,0)"),
              (t+.16, "opacity:1;transform:none")]
    s = 3.3 + R.random()*.5
    n += [(s, "opacity:.35;transform:translate(%dpx,%dpx)" % (R.randint(-26, 26), R.randint(-18, 18))), (s+.13, "opacity:0;transform:none"), (T, "opacity:0;transform:none")]
    adim(f"b{i}", n)
    govde.append(f'<g class="b{i} gz">{renkli(g)}</g>')

# --- 2. geçiş: tam isim; harf biçimine kırpılmış kod dokusu, karışarak yerine oturur
SON = T - 1.9
adim("dolgu", [(0, "opacity:0"), (4.6, "opacity:0"), (6.0, "opacity:.46"), (SON, "opacity:.46"), (SON+.4, "opacity:0"), (T, "opacity:0")], "linear")
ic = [f'<path class="dolgu" opacity=".46" fill="#dfe5ec" d="{ad}"/>']
N = 14
gruplar = [[] for _ in range(N)]
for x, y, o in hucre:
    # soldan sağa çözülme + rastgelelik
    i = int(max(0, min(N-1, (x-bx0)/(bx1-bx0)*N*.6 + R.random()*N*.4)))
    gruplar[i].append((x, y))
for i, g in enumerate(gruplar):
    a = 4.0 + i*.09
    bitis = SON + R.random()*.7
    adim(f"p{i}", ac_kapa([(a, a+.14, .7), (a+.42, a+.56, .8), (bitis, bitis+.15, .6)]))
    adim(f"q{i}", ac_kapa([(a+.14, a+.28, .7), (a+.56, a+.70, .9)] + sorted((t, t+.22, 1) for t in [R.uniform(7+j*4.6, 10+j*4.6) for j in range(5)])))
    qs = sorted(R.uniform(7, SON-1) for _ in range(3))
    adim(f"r{i}", ac_kapa([(a+.28, a+.42, .7), (a+.70, bitis, 1)]))
    ic.append(f'<g class="p{i} gz">{renkli(g)}</g>')
    ic.append(f'<g class="r{i}">{renkli(g)}</g>')
    ic.append(f'<g class="q{i} gz">{renkli(R.sample(g, max(3, len(g)//5)))}</g>')
govde.append(f'<g clip-path="url(#ad)">{"".join(ic)}</g>')
adim("cizgi", [(0, "opacity:0"), (5.2, "opacity:0"), (6.2, "opacity:.95"), (SON, "opacity:.95"), (SON+.4, "opacity:0"), (T, "opacity:0")], "linear")
govde.append(f'<path class="cizgi" opacity=".95" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round" d="{ad}"/>')

# --- 100 dilde merhaba: 4 dalga x 25; önce kod çöpü, bozuk, sonra gerçek kelime
DALGA, ILK, ARA, SURE = 4, 6.2, 5.9, 5.3
css.append(f"@keyframes h1{{0%{{opacity:.55}}{pc(.13)}{{opacity:0}}{pc(.39)}{{opacity:.7}}{pc(.52)}{{opacity:0}}{pc(SURE)}{{opacity:.6}}{pc(SURE+.13)},to{{opacity:0}}}}")
css.append(f"@keyframes h2{{0%{{opacity:0}}{pc(.13)}{{opacity:.65}}{pc(.26)}{{opacity:0}}{pc(.52)}{{opacity:.8}}{pc(.66)},to{{opacity:0}}}}")
css.append(f"@keyframes h3{{0%{{opacity:0}}{pc(.26)}{{opacity:.45}}{pc(.39)}{{opacity:0}}{pc(.66)}{{opacity:1}}{pc(SURE)},to{{opacity:0}}}}")
css.append("".join(f".h{i}{{animation:h{i} {T:g}s step-end infinite}}" for i in (1, 2, 3)))
sira = DILLER[:]
def cakis(a, b, p): return a[0]-p < b[2] and b[0]-p < a[2] and a[1]-p*.55 < b[3] and b[1]-p*.55 < a[3]
isim_kutu = (bx0, by0, bx1, by1)
yan = {}
for d in range(DALGA):
    dil = sira[d::DALGA]                       # büyük diller tüm dalgalara dağılır
    for deneme in range(4000):
        kutular, yer = [], []
        # geniş kelimeler önce yerleşir
        for ad_, m, f in sorted(dil, key=lambda q: -yol(q[1], q[2], 30)[1]):
            boy = R.choice([28, 30, 32, 35])
            _, _, k = yol(m, f, boy)
            aday = []
            for _ in range(500):
                x = R.uniform(30, W-30-(k[2]-k[0])) - k[0]
                yy = R.uniform(26, H-26-(k[3]-k[1])) - k[1]
                kk = (x+k[0], yy+k[1], x+k[2], yy+k[3])
                if cakis(kk, isim_kutu, 24) or any(cakis(kk, q, 26) for q in kutular): continue
                # en yakın komşudan en uzak aday: selamlar eşit dağılır
                uz = min([max(max(kk[0]-q[2], q[0]-kk[2]), 2.2*max(kk[1]-q[3], q[1]-kk[3])) for q in kutular] or [0])
                aday.append((uz, x, yy, kk))
                if len(aday) == 40: break
            if not aday: break
            _, x, yy, kk = max(aday)
            kutular.append(kk); yer.append((m, f, boy, x, yy, kk))
        if len(yer) == len(dil): break
    else: raise SystemExit("yerleşmedi")
    print("dalga", d+1, "deneme", deneme+1, len(yer))
    R.shuffle(yer)
    for s in range(9):
        t0 = ILK + d*ARA + s*.09
        kat = {1: "", 2: "", 3: ""}
        for j, (m, f, boy, x, yy, kk) in enumerate(yer[s::9]):
            r = RENK[(s*3+j*5+d) % 8]
            gen = kk[2]-kk[0]; n = max(3, round(gen/15.5)); cy = (kk[1]+kk[3])/2 + 8
            for q in (1, 2):
                o = gen/n/9.9                          # KOD karakterlerinin adımı 9.9
                kat[q] += f'<g fill="{r}" transform="translate({kk[0]:.0f} {cy-12.2*o:.0f}) scale({o:.2f})">' + "".join(
                    f'<use href="#k{R.randrange(len(KOD))}" x="{c*9.9:.0f}"/>' for c in range(n)) + "</g>"
            kat[3] += f'<path fill="{r}" d="{yol(m, f, boy, x, yy)[0]}"/>'
        for q in (1, 2, 3):
            govde.append(f'<g class="h{q}{"" if q == 3 and d == 0 else " gz"}" style="animation-delay:{t0-T:.2f}s">{kat[q]}</g>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Eyyüp Babat, 100 dilde merhaba">
<title>Eyyüp Babat, 100 dilde merhaba</title>
<style>.gz{{opacity:0}}{"".join(css)}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<defs>{defs}<clipPath id="ad"><path d="{ad}"/></clipPath><clipPath id="e"><rect width="{W}" height="{H}" rx="16"/></clipPath></defs>
<g clip-path="url(#e)"><rect width="{W}" height="{H}" fill="#07090d"/>{"".join(govde)}</g>
<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="15.5" fill="none" stroke="#30363d" stroke-width="1.5"/>
</svg>'''
open(sys.argv[1], "w").write(svg)
print(len(svg)//1024, "KB", len(hucre), "hücre")
