"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
LOGO = (HERE / "logo.svg").read_text(encoding="utf-8")
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@500;600;700&family=Syne:wght@700;800&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#f6f1ea;font-family:"Public Sans";color:#2a201b;position:relative}}
.sx{{position:absolute;left:70px;top:70px;width:640px}}
.logo{{width:430px;color:#2a201b}} .logo svg{{width:100%;height:auto;display:block}}
.occ{{margin-top:34px;font:600 26px/1.2 "Public Sans";color:#b3303a}}
h1{{font:700 52px/1.05 "Syne";margin-top:12px;letter-spacing:-.01em}}
.badges{{display:flex;gap:14px;margin-top:34px}}
.b{{font:700 24px/1 "Public Sans";padding:14px 22px;border-radius:999px;background:#2a201b;color:#fff}}
.b.l{{background:transparent;color:#2a201b;border:2px solid #2a201b}}
.ov{{position:absolute;right:80px;top:40px;width:400px;height:540px;border-radius:50%;overflow:hidden;outline:2px solid #5b3b2c;outline-offset:12px;box-shadow:0 30px 60px -20px rgba(42,32,27,.5)}}
.ov img{{width:100%;height:100%;object-fit:cover}}
.ring{{position:absolute;left:0;right:0;bottom:0;height:20px;background:#2a201b}}
</style></head><body>
<div class="sx"><div class="logo">{LOGO}</div><p class="occ">Parrucchieri in Piazza Volta, Como</p>
<h1>Tagli moda, colore ed estensioni</h1>
<div class="badges"><span class="b">4,8 su Google</span><span class="b l">Orario continuato</span></div></div>
<div class="ov"><img src="{IMG}/capolavoro-martina.jpg"></div><div class="ring"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
