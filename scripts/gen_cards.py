"""Gera os cartões SVG (estilo bento, tema escuro) para o README do perfil."""
import base64, math, subprocess, sys, pathlib

OUT = pathlib.Path(sys.argv[1])
SHOTS = pathlib.Path(sys.argv[2])  # pasta com home.jpg (print do imporluxus.com)
OUT.mkdir(parents=True, exist_ok=True)

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
BG, CARD, LINE = "#0b0b0c", "#161618", "#26262a"
TXT, MUTED, DIM = "#f2f2f3", "#9a9aa2", "#6b6b73"
GREEN, GREEN_BG = "#3ddc84", "#13301f"
ACCENT = "#7aa2ff"

STYLE = f"""<style>
  .t {{ font-family: {FONT}; fill: {TXT}; }}
  .m {{ font-family: {FONT}; fill: {MUTED}; }}
  .d {{ font-family: {FONT}; fill: {DIM}; }}
  .mono {{ font-family: {MONO}; fill: {DIM}; }}
</style>"""


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">{STYLE}'
            f'{body}</svg>')


def card(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="{CARD}" stroke="{LINE}"/>'


def text(x, y, s, cls="t", size=16, weight=400, extra=""):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" font-weight="{weight}" {extra}>{s}</text>'


def chip(x, y, label, fill="#202024", color=TXT, size=13):
    w = int(len(label) * size * 0.58) + 26
    return (f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="15" fill="{fill}" stroke="{LINE}"/>'
            f'<text x="{x + w / 2}" y="{y + 20}" text-anchor="middle" font-family="{FONT}" '
            f'font-size="{size}" font-weight="500" fill="{color}">{label}</text>'), w


def chips(x, y, labels, maxw, **kw):
    out, cx, cy = [], x, y
    for lab in labels:
        c, w = chip(cx, cy, lab, **kw)
        if cx + w > x + maxw:
            cx, cy = x, cy + 40
            c, w = chip(cx, cy, lab, **kw)
        out.append(c)
        cx += w + 10
    return "".join(out)


# Mockup de portátil com o imporluxus.com (no lugar da foto) -------------------
# home.jpg é 960x600 (de 1440x900); a barra de aviso do topo (64px no original)
# fica escondida deslocando a imagem para cima.
def laptop_card():
    b64 = base64.b64encode((SHOTS / "home.jpg").read_bytes()).decode()
    out = ('<defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1">'
           '<stop offset="0" stop-color="#1d1d22"/><stop offset="1" stop-color="#121214"/>'
           '</linearGradient></defs>')
    out += f'<rect x="20" y="20" width="280" height="280" rx="20" fill="url(#lg)" stroke="{LINE}"/>'
    sx, sy, sw, sh = 41, 74, 238, 133
    img_h = sw * 600 / 960
    hide = img_h * 64 / 900
    out += f'<rect x="34" y="66" width="252" height="148" rx="10" fill="#2c2c31" stroke="#3d3d44"/>'
    out += f'<circle cx="160" cy="70.5" r="1.6" fill="#4a4a52"/>'
    out += (f'<clipPath id="scr"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="3"/></clipPath>'
            f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="3" fill="#fff"/>'
            f'<image x="{sx}" y="{sy - hide:.1f}" width="{sw}" height="{img_h:.1f}" '
            f'clip-path="url(#scr)" href="data:image/jpeg;base64,{b64}"/>')
    out += ('<path d="M24 214 H296 V219 Q296 226 288 226 H32 Q24 226 24 219 Z" fill="#3d3d44"/>'
            '<rect x="134" y="214" width="52" height="4" rx="2" fill="#26262a"/>')
    out += text(160, 262, "imporluxus.com", "t", 15, 600, 'text-anchor="middle"')
    out += text(160, 282, "built from scratch", "d", 12, 400, 'text-anchor="middle"')
    return out


# 1) Hero: mockup do imporluxus.com + sobre mim --------------------------------
def hero():
    body = laptop_card()
    body += card(320, 20, 660, 280)
    x = 352
    body += text(x, 58, "tomvgaspar / README.md", "mono", 13)
    body += text(x, 104, "Olá! I'm Tomás 👋", "t", 34, 700)
    lines = [
        "WordPress &amp; WooCommerce developer from Portugal.",
        "I build custom e-commerce for real production stores,",
        "B2B and B2C: themes, plugins and internal tools that run",
        "a business every day. No demos, no page builders.",
    ]
    for i, l in enumerate(lines):
        body += f'<text x="{x}" y="{146 + i * 26}" class="m" font-size="17">{l}</text>'
    body += chips(x, 250, ["📍 Portugal", "🌐 tomasvg.com", "🔁 Always improving"], 600)
    return svg(1000, 320, body)


# 2) Projeto em destaque + PageSpeed ------------------------------------------
def gauge(cx, cy, score, label):
    r = 34
    c = 2 * math.pi * r
    color = GREEN if score >= 90 else "#ffa400" if score >= 50 else "#ff4e42"
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GREEN_BG}" stroke="#1f3a29" stroke-width="7"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="7" '
            f'stroke-linecap="round" stroke-dasharray="{c * score / 100:.1f} {c:.1f}" '
            f'transform="rotate(-90 {cx} {cy})"/>'
            f'<text x="{cx}" y="{cy + 8}" text-anchor="middle" font-family="{FONT}" font-size="22" '
            f'font-weight="700" fill="{color}">{score}</text>'
            f'<text x="{cx}" y="{cy + 60}" text-anchor="middle" class="m" font-size="13">{label}</text>')


def project():
    body = card(20, 20, 560, 300)
    x = 52
    body += text(x, 58, "FEATURED PROJECT", "d", 12, 600, 'letter-spacing="1.5"')
    body += text(x, 104, "imporluxus.com", "t", 36, 700)
    for i, l in enumerate([
        "A full B2B + B2C online store running on a",
        "WordPress theme I built from scratch, plus the",
        "staff panel and app that keep it running.",
    ]):
        body += f'<text x="{x}" y="{142 + i * 25}" class="m" font-size="16">{l}</text>'
    body += chips(x, 232, ["Custom theme", "WooCommerce", "B2B pricing", "Own staff panel",
                           "Auto deploy"], 500)

    body += card(600, 20, 380, 300)
    body += text(632, 58, "PAGESPEED · DESKTOP", "d", 12, 600, 'letter-spacing="1.5"')
    for i, (s, l) in enumerate([(97, "Performance"), (94, "Accessibility"),
                                (96, "Best Practices"), (100, "SEO")]):
        body += gauge(660 + i * 87, 130, s, l)
    body += f'<line x1="632" y1="226" x2="948" y2="226" stroke="{LINE}"/>'
    for i, (k, v) in enumerate([("LCP", "0.8 s"), ("FCP", "0.5 s"), ("CLS", "0.07")]):
        cx = 668 + i * 108
        body += text(cx, 262, v, "t", 22, 700, 'text-anchor="middle"')
        body += text(cx, 286, k, "d", 12, 600, 'text-anchor="middle" letter-spacing="1"')
    return svg(1000, 340, body)


# 3) Funcionalidades (grelha 2x2) ---------------------------------------------
def features():
    groups = [
        ("💶", "B2B pricing & catalog", [
            "Tiered prices per customer group",
            "B2B sign-up, price tables, quick order",
            "Fuzzy live search, kits and pairs",
            "Back-in-stock alerts, new releases"]),
        ("🛒", "Checkout & shipping", [
            "Multi-step checkout with order split",
            "Portuguese postcode autofill",
            "MB WAY with countdown",
            "Delivery zones, rates and estimates"]),
        ("📦", "After the sale", [
            "Tracking timeline with 17TRACK",
            "Email center with reminders",
            "Invoices, incidents and reorder",
            "Email code login, lists, coupons"]),
        ("⚡", "Performance", [
            "Single minified CSS bundle",
            "Self-hosted fonts and scripts",
            "Responsive images with srcset",
            "Layout reserved before JS"]),
    ]
    body = ""
    for i, (ico, title, items) in enumerate(groups):
        x = 20 + (i % 2) * 490
        y = 20 + (i // 2) * 220
        body += card(x, y, 470, 200)
        body += text(x + 30, y + 46, f"{ico}  {title}", "t", 20, 700)
        for j, it in enumerate(items):
            yy = y + 84 + j * 30
            body += f'<circle cx="{x + 36}" cy="{yy - 5}" r="3.5" fill="{GREEN}"/>'
            body += text(x + 52, yy, it, "m", 15.5)
    return svg(1000, 460, body)


# 4) Também a construir + stack ----------------------------------------------
def stack():
    body = card(20, 20, 470, 220)
    body += text(52, 58, "ALSO BUILDING", "d", 12, 600, 'letter-spacing="1.5"')
    for j, (ico, t, s) in enumerate([
        ("🧭", "Staff operations panel", "orders, WMS, reports"),
        ("📱", "Companion mobile app", "Ionic + Capacitor"),
        ("🚀", "Automated deploys", "push to main, it goes live"),
    ]):
        y = 100 + j * 46
        body += text(52, y, ico, "t", 20)
        body += text(86, y, t, "t", 16, 600)
        body += text(86, y + 19, s, "d", 13)
    body += card(510, 20, 470, 220)
    body += text(542, 58, "TECH STACK", "d", 12, 600, 'letter-spacing="1.5"')
    body += chips(542, 82, ["WordPress", "WooCommerce", "PHP", "JavaScript", "HTML", "CSS",
                            "Ionic", "Angular", "MySQL", "GitHub Actions"], 410)
    return svg(1000, 260, body)


for name, fn in [("hero", hero), ("project", project), ("features", features), ("stack", stack)]:
    (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")
    print(name, (OUT / f"{name}.svg").stat().st_size)
