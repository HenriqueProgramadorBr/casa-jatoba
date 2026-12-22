"""Gera as ilustrações originais de assets/img (estilo impressão em poucas cores).
Uso: python3 tools/gerar_ilustracoes.py
"""
import math
import random
from pathlib import Path

PAPEL, CAFE, CEREJA, FOLHA, MEL = "#F4EEE3", "#2B1B14", "#8E2F2A", "#4A5A3A", "#D9A25A"
CREME, LEITE = "#E7DAC3", "#FBF7EF"
OUT = Path(__file__).resolve().parent.parent / "assets" / "img"
rnd = random.Random(27)


def svg(nome, w, h, fundo, corpo):
    grao = (f'<filter id="g" x="0" y="0" width="100%" height="100%">'
            '<feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="4"/>'
            '<feColorMatrix values="0 0 0 0 .17  0 0 0 0 .11  0 0 0 0 .08  0 0 0 .22 0"/></filter>')
    (OUT / f"{nome}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f'<defs>{grao}</defs><rect width="{w}" height="{h}" fill="{fundo}"/>{corpo}'
        f'<rect width="{w}" height="{h}" filter="url(#g)"/></svg>\n', encoding="utf-8")


def circ(x, y, r, cor, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{cor}" {extra}/>'


def folha(x, y, comp, ang, cor=FOLHA):
    l = comp * .32
    return (f'<g transform="translate({x} {y}) rotate({ang})">'
            f'<path d="M0 0C{comp*.25} {-l} {comp*.72} {-l} {comp} 0C{comp*.72} {l} {comp*.25} {l} 0 0Z" fill="{cor}"/>'
            f'<path d="M4 0Q{comp*.5} {l*.12} {comp*.92} 0" stroke="{PAPEL}" stroke-width="3" fill="none" opacity=".55"/></g>')


def grao(x, y, r, ang, cor=CAFE):
    return (f'<g transform="translate({x} {y}) rotate({ang})"><ellipse rx="{r}" ry="{r*.7}" fill="{cor}"/>'
            f'<path d="M{-r*.85} 0C{-r*.3} {-r*.35} {r*.3} {r*.35} {r*.85} 0" stroke="{MEL}" '
            f'stroke-width="{r*.12}" fill="none" stroke-linecap="round"/></g>')


def ramo(x, y, esc=1.0, ang=0):
    s = f'<g transform="translate({x} {y}) rotate({ang}) scale({esc})">'
    s += f'<path d="M0 0C140 -30 300 -20 470 -90" stroke="{CAFE}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    for fx, fy, c, a in [(60, -12, 190, -62), (150, -26, 210, 48), (260, -30, 200, -55), (350, -52, 170, 40), (462, -88, 140, -22)]:
        s += folha(fx, fy, c, a)
    for bx, by in [(105, -5), (128, -32), (140, 0), (225, -40), (250, -10), (270, -44), (395, -70), (418, -48)]:
        s += circ(bx, by, 19, CEREJA) + circ(bx - 6, by - 6, 4.5, CREME, 'opacity=".8"')
    return s + "</g>"


def xicara(x, y, r):
    """Xícara vista de cima, com pires, asa e desenho no leite."""
    s = circ(x + 18, y + 26, r * 1.42, CAFE, 'opacity=".2"')
    s += circ(x, y, r * 1.42, LEITE) + circ(x, y, r * 1.18, "none", f'stroke="{CEREJA}" stroke-width="5"')
    s += f'<rect x="{x+r*.8}" y="{y-r*.17}" width="{r*.55}" height="{r*.34}" rx="{r*.17}" fill="{LEITE}" stroke="{CREME}" stroke-width="6"/>'
    s += circ(x, y, r, LEITE, f'stroke="{CREME}" stroke-width="10"') + circ(x, y, r * .83, "#7A4526") + circ(x, y, r * .7, "#8F5631")
    for i, k in enumerate([.46, .36, .26]):
        cy = y - r * .2 + i * r * .2
        w = r * k
        s += f'<path d="M{x-w} {cy}Q{x} {cy+w*.9} {x+w} {cy}Q{x} {cy+w*.35} {x-w} {cy}Z" fill="{CREME}"/>'
    return s + f'<path d="M{x} {y-r*.45}L{x} {y+r*.55}" stroke="{CREME}" stroke-width="5" stroke-linecap="round"/>'


# Capa
c = f'<rect y="760" width="1000" height="490" fill="{CAFE}"/>'
c += f'<circle cx="780" cy="260" r="330" fill="{MEL}"/>'
c += ramo(-40, 330, 1.35, -4)
c += xicara(500, 760, 245)
c += ramo(1040, 1190, 1.0, 188)
for _ in range(16):
    c += grao(rnd.randint(40, 420), rnd.randint(1040, 1215), 27, rnd.randint(0, 180), CEREJA)
svg("capa", 1000, 1250, CEREJA, c)

# Coador
c = f'<rect y="690" width="800" height="310" fill="{CAFE}"/>'
c += f'<path d="M255 250H545L455 470H345Z" fill="{LEITE}"/><rect x="230" y="225" width="340" height="34" rx="17" fill="{CEREJA}"/>'
c += f'<rect x="300" y="470" width="200" height="30" rx="15" fill="{CEREJA}"/>'
c += f'<path d="M400 500V590" stroke="{CAFE}" stroke-width="10" stroke-linecap="round" stroke-dasharray="26 18"/>'
c += f'<path d="M270 590H530L505 860Q502 885 475 885H325Q298 885 295 860Z" fill="{LEITE}" opacity=".85"/>'
c += f'<path d="M285 740H516L505 860Q502 875 475 875H325Q298 875 295 860Z" fill="#7A4526"/>'
c += f'<path d="M340 190C300 140 380 110 340 60M440 190C400 140 480 110 440 60" stroke="{CAFE}" stroke-width="9" fill="none" stroke-linecap="round" opacity=".45"/>'
svg("coador", 800, 1000, MEL, c)

# Ramo com frutos
svg("ramo", 1000, 750, PAPEL, f'<circle cx="640" cy="360" r="270" fill="{CREME}"/>' + ramo(90, 520, 1.6, -8))

# Pão de queijo
c = f'<ellipse cx="500" cy="450" rx="370" ry="245" fill="{CAFE}" opacity=".25"/><ellipse cx="500" cy="405" rx="370" ry="245" fill="{LEITE}"/>'
c += f'<ellipse cx="500" cy="405" rx="300" ry="192" fill="none" stroke="{CEREJA}" stroke-width="7"/>'
for x, y, r in [(385, 345, 112), (600, 350, 105), (495, 455, 122)]:
    c += circ(x + 10, y + 18, r, CAFE, 'opacity=".25"') + circ(x, y, r, MEL)
    c += circ(x - r * .22, y - r * .28, r * .48, "#E9C07E")
    for _ in range(9):
        c += circ(x + rnd.randint(-70, 70), y + rnd.randint(-55, 70), rnd.randint(4, 9), "#A8692F", 'opacity=".7"')
svg("pao-de-queijo", 1000, 750, FOLHA, c)

# Grãos
c = "".join(grao(rnd.randint(0, 800), rnd.randint(0, 800), rnd.randint(34, 52), rnd.randint(0, 180),
                 rnd.choice([MEL if False else "#6B3F26", "#8A5433", CEREJA, "#4A2C1D"])) for _ in range(190))
svg("graos", 800, 800, CAFE, c)

# Bolo
c = f'<rect y="560" width="800" height="240" fill="{CEREJA}"/><ellipse cx="400" cy="600" rx="290" ry="70" fill="{LEITE}"/>'
c += f'<path d="M190 420L560 330L620 445V585L190 585Z" fill="{MEL}"/><path d="M190 420L560 330L620 445L250 480Z" fill="#EBC584"/>'
c += f'<path d="M190 505L620 500V525L190 530Z" fill="{CAFE}" opacity=".8"/>'
c += f'<path d="M190 420L560 330L620 445L250 480Z" fill="{CAFE}" opacity=".85" transform="translate(0 -6)"/>'
c += folha(420, 385, 120, -35) + circ(415, 385, 22, CEREJA)
svg("bolo", 800, 800, CREME, c)

# Mesa junto à janela
c = f'<path d="M90 0H520V560H90Z" fill="{MEL}"/><path d="M305 0V560M90 250H520" stroke="{PAPEL}" stroke-width="18"/>'
c += f'<path d="M90 560L520 560L900 750L330 750Z" fill="{MEL}" opacity=".35"/>'
c += f'<ellipse cx="640" cy="520" rx="230" ry="46" fill="{CAFE}"/><path d="M630 540H655L668 750H618Z" fill="{CAFE}"/>'
c += f'<path d="M575 440H665L655 510Q650 520 620 520Q590 520 585 510Z" fill="{LEITE}"/><path d="M663 455Q705 455 660 495" stroke="{LEITE}" stroke-width="12" fill="none"/>'
c += ramo(690, 505, .55, -62)
svg("mesa", 1000, 750, FOLHA, c)

# Imagem de compartilhamento (Open Graph); convertida para PNG em tools/qa.py
c = f'<circle cx="930" cy="315" r="300" fill="{MEL}"/>' + xicara(930, 315, 170)
c += (f'<text x="80" y="300" font-family="Georgia,serif" font-size="92" fill="{PAPEL}">Casa Jatobá</text>'
      f'<text x="84" y="370" font-family="Arial,sans-serif" font-size="30" fill="{PAPEL}">Cafeteria fictícia · projeto conceitual</text>')
svg("og", 1200, 630, CEREJA, c)

(OUT / "favicon.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="{CEREJA}"/>'
    f'<g transform="translate(32 32) rotate(-35)"><ellipse rx="22" ry="16" fill="{PAPEL}"/>'
    f'<path d="M-19 0C-7 -8 7 8 19 0" stroke="{CEREJA}" stroke-width="4" fill="none"/></g></svg>\n', encoding="utf-8")
print("ok")
