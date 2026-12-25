"""Gera os cartões SVG do perfil (estilo terminal).

Uso: python3 scripts/gen_cards.py
"""
import hashlib, pathlib, textwrap
from html import escape

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
CARD, LINE, TXT, MUTED = "#0b150e", "#1b2b1f", "#eef7f0", "#8fae98"
LV = ["#122117", "#0e4429", "#006d32", "#26a641", "#39d353"]

FONT = {
    "T": "11111 00100 00100 00100 00100 00100 00100",
    "O": "01110 10001 10001 10001 10001 10001 01110",
    "M": "10001 11011 10101 10101 10001 10001 10001",
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110",
    "G": "01110 10001 10000 10111 10001 10001 01110",
    "P": "11110 10001 10001 11110 10000 10000 10000",
    "R": "11110 10001 10001 11110 10100 10010 10001",
}


def sq(x, y, s, level):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{s}" height="{s}" rx="2" fill="{LV[level]}"/>'


def t(x, y, s, size=16, fill=TXT, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>')


def save(name, h, body, label):
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}" '
        f'role="img" aria-label="{escape(label)}"><rect x="1" y="1" width="998" height="{h - 2}" rx="16" '
        f'fill="{CARD}" stroke="{LINE}"/>{body}</svg>', encoding="utf-8")


def head(title, cmd):
    icon = "".join(sq(30 + i % 3 * 11, 24 + i // 3 * 11, 8, l) for i, l in enumerate([2, 3, 4, 2, 1, 4]))
    return icon + t(74, 41, title, 22, weight=700) + t(84 + len(title) * 13.3, 41, cmd, 15, MUTED)


def word(text, x0, y0, step):
    """Nome em quadrados; 9 linhas (2 para o acento + 7 da letra)."""
    on, col = set(), 0
    for ch in text:
        base = "A" if ch == "Á" else ch
        for r, row in enumerate(FONT[base].split()):
            on |= {(col + c, r + 2) for c, v in enumerate(row) if v == "1"}
        if ch == "Á":
            on |= {(col + 3, 0), (col + 2, 1)}
        col += 6
    return "".join(sq(x0 + c * step, y0 + r * step, step - 3, 4 if (c, r) in on else 0)
                   for c in range(35) for r in range(9))


def portrait(x0=36, y0=45, size=300):
    """Retrato a partir de assets/retrato.txt (um dígito 0-4 por quadrado)."""
    rows = (OUT / "retrato.txt").read_text().split()
    step = size / len(rows)
    return "".join(sq(x0 + c * step, y0 + r * step, round(step - 1.3, 1), int(v))
                   for r, row in enumerate(rows) for c, v in enumerate(row))


def hero():
    b = portrait() + t(385, 45, "~/tomvgaspar $ whoami", 16, MUTED)
    b += word("TOMÁS", 385, 58, 11) + word("GASPAR", 385, 164, 11)
    b += t(385, 298, "Programador WordPress & WooCommerce", 23, weight=700)
    b += t(385, 330, "Portugal · tomasvg.com", 16, MUTED)
    save("hero", 390, b, "Tomás Gaspar, programador WordPress e WooCommerce, Portugal")


def about():
    log = [("Construo e-commerce à medida, B2B e B2C", "agora"),
           ("Tema WordPress feito de raiz para imporluxus.com", "loja"),
           ("Painel interno: encomendas, armazém, relatórios", "operações"),
           ("App móvel com Ionic + Capacitor", "mobile"),
           ("Deploy automático: push para main e fica online", "infra")]
    b = head("Sobre", "git log --graph")
    b += f'<path d="M45 90V{90 + (len(log) - 1) * 40}" stroke="{LV[3]}" stroke-width="3"/>'
    for i, (msg, tag) in enumerate(log):
        y = 90 + i * 40
        b += sq(38, y - 7, 14, 4 if i == 0 else 3)
        b += t(68, y + 6, hashlib.sha1(msg.encode()).hexdigest()[:7], 17, LV[3])
        x = 150
        if i == 0:
            b += t(x, y + 6, "(HEAD -> main)", 17, LV[4], 700)
            x = 305
        b += t(x, y + 6, msg, 17) + t(966, y + 6, tag, 15, MUTED, anchor="end")
    save("about", 90 + len(log) * 40, b, ". ".join(m for m, _ in log))


def box(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="{LINE}"/>'


def lines(x, y, rows, size=17, gap=26, fill=TXT):
    return "".join(t(x, y + i * gap, r, size, fill) for i, r in enumerate(rows))


def bullets(x, y, items, size=15, gap=25):
    return "".join(sq(x, y + i * gap - 9, 9, 4) + t(x + 20, y + i * gap, item, size)
                   for i, item in enumerate(items))


def wrapped(x, y, items):
    """Lista com quebra de linha; devolve o SVG e o y a seguir à última linha."""
    out = ""
    for item in items:
        out += sq(x, y - 9, 9, 4)
        for row in textwrap.wrap(item, 50):
            out += t(x + 20, y, row, 14)
            y += 19
        y += 7
    return out, y


def projects():
    cards, y = "", 66
    for title, items, tech in [
            ("Trabalho no terreno", [
                "Gestão territorial, dividida por zonas e locais menores",
                "Contagem de moradas, categorias, zonas e territórios",
                "Lembretes de datas a cumprir: fora do prazo e a expirar",
                "Gestão de procura, com tracking de localização e desenho ao vivo no mapa"],
             "React · Firebase · Leaflet · PWA"),
            ("Gestão de Material e Pessoal", [
                "Criação de itens, com dados técnicos, fichas de segurança e controlo de "
                "levantamento com picagem de cartão ou QR Code",
                "Entrega e devolução com código QR",
                "Entrega recusada a membros não aprovados",
                "Escala de partes por pessoa",
                "Gestão de pessoas e equipas"], "Node.js · Express · MySQL")]:
        body, end = wrapped(508, y + 76, items)
        h = end - y + 30
        cards += box(486, y, 484, h) + t(508, y + 38, title, 21, LV[4], 700) + body
        cards += t(508, y + h - 16, tech, 13, MUTED)
        y += h + 10
    left = y - 76
    b = head("Projetos", "ls ~/projetos") + box(30, 66, 440, left)
    b += t(52, 112, "imporluxus.com", 30, LV[4], 700)
    b += lines(52, 150, ["Loja online B2B e B2C, com tema feito", "de raiz e as ferramentas que a fazem",
                         "funcionar todos os dias."], 16)
    b += bullets(52, 254, ["Preços por grupo de cliente", "Registo B2B e encomenda rápida",
                           "Pesquisa tolerante a erros", "Checkout por passos", "Zonas, portes e prazos",
                           "Seguimento de envios", "Painel de encomendas e armazém", "Emails automáticos",
                           "App móvel"], 15, 29)
    b += t(52, 66 + left - 22, "WordPress · WooCommerce · PHP · Ionic", 13, MUTED)
    save("projects", y + 12, b + cards,
         "Projetos: imporluxus.com, uma app de trabalho no terreno e outra de gestão de material e pessoal")


def stack():
    cols = [("Web", ["PHP", "JavaScript", "Node.js", "React", "HTML & CSS"]),
            ("E-commerce", ["WordPress", "WooCommerce", "REST APIs", "MySQL & Firebase"]),
            ("Apps e deploy", ["Ionic", "Angular", "SwiftUI", "GitHub Actions"])]
    b = head("Tecnologias", "ls ~/stack")
    for i, (title, items) in enumerate(cols):
        x = 32 + i * 325
        b += t(x, 86, title, 16, MUTED, 700)
        for j, item in enumerate(items):
            b += sq(x, 106 + j * 34, 14, 4 - i) + t(x + 26, 119 + j * 34, item, 18)
    save("stack", 284, b, "Tecnologias: " + ", ".join(x for _, l in cols for x in l))


if __name__ == "__main__":
    hero()
    about()
    projects()
    stack()
