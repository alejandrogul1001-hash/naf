# QR del NAF: módulos azules redondeados, ojos con acento rojo, logo al centro y marco con llamada. Uso: uv run --with qrcode --with pillow python qr.py
import qrcode
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

URL = "https://alejandrogul1001-hash.github.io/naf/"
D = Path(__file__).parent
AZUL, AZUL2, ROJO, ORO = (1, 5, 161), (27, 54, 198), (202, 7, 14), (255, 216, 77)

q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, border=0); q.add_data(URL); q.make(fit=True)
M = q.get_matrix(); n = len(M); S = 40; Q = n * S
qr = Image.new("RGBA", (Q, Q), (255, 255, 255, 0)); d = ImageDraw.Draw(qr)
eyes = [(0, 0), (0, n - 7), (n - 7, 0)]
def in_eye(r, c): return any(er <= r < er + 7 and ec <= c < ec + 7 for er, ec in eyes)
for r in range(n):
    for c in range(n):
        if M[r][c] and not in_eye(r, c):
            t = (r + c) / (2 * n); col = tuple(int(AZUL[i] + (AZUL2[i] - AZUL[i]) * t) for i in range(3))
            d.rounded_rectangle([c * S + 2, r * S + 2, c * S + S - 2, r * S + S - 2], radius=S * .3, fill=col)
for er, ec in eyes:   # ojos: anillo azul y centro rojo
    x, y = ec * S, er * S
    d.rounded_rectangle([x, y, x + 7 * S, y + 7 * S], radius=S * 1.8, fill=AZUL)
    d.rounded_rectangle([x + S, y + S, x + 6 * S, y + 6 * S], radius=S * 1.3, fill="white")
    d.rounded_rectangle([x + 2 * S, y + 2 * S, x + 5 * S, y + 5 * S], radius=S * .9, fill=ROJO)
# logo al centro (≈22 % del ancho, cabe en la corrección H)
logo = Image.open(D / "logo_naf.png").convert("RGBA"); lw = int(Q * .30); lh = int(lw * logo.height / logo.width)
logo = logo.resize((lw, lh), Image.LANCZOS); pad = int(S * .6)
bx0, by0 = (Q - lw) // 2 - pad, (Q - lh) // 2 - pad
d.rounded_rectangle([bx0, by0, bx0 + lw + 2 * pad, by0 + lh + 2 * pad], radius=S, fill="white", outline=ORO, width=8)
qr.alpha_composite(logo, ((Q - lw) // 2, (Q - lh) // 2))

# tarjeta con marco NAF
W, H = Q + 340, Q + 700
card = Image.new("RGB", (W, H), AZUL); cd = ImageDraw.Draw(card)
for i in range(H):   # degradado azul
    t = i / H; cd.line([(0, i), (W, i)], fill=tuple(int(AZUL2[k] * (1 - t) + 2 * t) for k in range(3)))
cd.rectangle([0, H - 26, W, H], fill=ROJO); cd.rectangle([W // 3, H - 26, 2 * W // 3, H], fill=ORO)
cd.rounded_rectangle([90, 290, W - 90, 290 + Q + 160], radius=60, fill="white")
card.paste(qr, (170, 370), qr)
def font(sz, bold=True):
    for f in (["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"] if bold else ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]):
        if Path(f).exists(): return ImageFont.truetype(f, sz)
    return ImageFont.load_default()
def center(y, txt, f, col):
    w = cd.textlength(txt, font=f); cd.text(((W - w) / 2, y), txt, font=f, fill=col)
center(60, "ESCANEA Y CONOCE", font(110), "white")
center(190, "MÁS DEL NAF", font(60), ORO)
y = 290 + Q + 200
center(y, "Fomentando la cultura tributaria", font(72), "white")
center(y + 100, "Orientación gratuita · SRI · Facebook", font(50, False), (200, 214, 255))
card.save(D / "qr_naf.png")
solo = Image.new("RGBA", (Q + 4 * S, Q + 4 * S), "white"); solo.alpha_composite(qr, (2 * S, 2 * S)); solo.convert("RGB").save(D / "qr_naf_solo.png")   # con margen blanco
print("ok", n, "módulos", card.size)
