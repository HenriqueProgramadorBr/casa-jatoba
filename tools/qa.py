"""Testes no Chromium (Playwright). Uso:
    python3 tools/qa.py [caminho/para/axe.min.js] [pasta-das-capturas]
Também gera assets/img/og.png a partir de og.svg.
"""
import functools
import json
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
AXE = Path(sys.argv[1]) if len(sys.argv) > 1 else None
SHOTS = Path(sys.argv[2]) if len(sys.argv) > 2 else RAIZ / "docs" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)


class Quieto(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


servidor = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quieto, directory=str(RAIZ)))
threading.Thread(target=servidor.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{servidor.server_port}/index.html"
resultados = []


def ok(nome, condicao, detalhe=""):
    resultados.append((nome, bool(condicao), detalhe))


def revelar(pg):
    pg.evaluate("""async () => {
        document.documentElement.style.scrollBehavior = 'auto';
        document.querySelectorAll('img').forEach(i => i.loading = 'eager');
        document.querySelectorAll('.revelar').forEach(e => e.classList.add('visivel'));
        await Promise.all([...document.images].map(i => i.decode().catch(() => {})));
        await document.fonts.ready;
    }""")
    pg.wait_for_timeout(900)


with sync_playwright() as p:
    nav = p.chromium.launch()

    pg = nav.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(URL.replace("index.html", "assets/img/og.svg"))
    pg.screenshot(path=str(RAIZ / "assets" / "img" / "og.png"))
    pg.close()

    for largura, altura in [(320, 700), (360, 780), (768, 1024), (1280, 800), (1440, 900)]:
        pg = nav.new_page(viewport={"width": largura, "height": altura})
        erros = []
        pg.on("console", lambda m: m.type == "error" and erros.append(m.text))
        pg.on("pageerror", lambda e: erros.append(str(e)))
        pg.on("requestfailed", lambda r: erros.append(r.url))
        pg.on("response", lambda r: r.status >= 400 and erros.append(r.url))
        pg.goto(URL, wait_until="networkidle")
        pg.screenshot(path=str(SHOTS / f"capa-{largura}.png"))
        revelar(pg)
        sobra = pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
        ok(f"{largura}px sem rolagem horizontal", sobra <= 0, f"sobra={sobra}")
        ok(f"{largura}px sem erros de console ou rede", not erros, "; ".join(erros))
        pg.screenshot(path=str(SHOTS / f"pagina-{largura}.png"), full_page=True)
        pg.close()

    pg = nav.new_page(viewport={"width": 1280, "height": 800}, reduced_motion="reduce")
    pg.goto(URL, wait_until="networkidle")
    quebrados = pg.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].map(a=>a.hash).filter(h=>!document.querySelector(h))")
    ok("âncoras internas existem", not quebrados, str(quebrados))
    ok("um único h1", pg.locator("h1").count() == 1)
    pg.keyboard.press("Tab")
    ok("primeiro Tab foca 'Pular para o conteúdo'", pg.evaluate("document.activeElement.className") == "pular")

    pg.click("#aba-gelados")
    ok("aba Gelados troca o painel", pg.is_visible("#p-gelados") and not pg.is_visible("#p-cafes"))
    pg.keyboard.press("ArrowRight")
    ok("seta direita avança a aba", pg.is_visible("#p-mesa"))
    pg.keyboard.press("Home")
    ok("Home volta à primeira aba", pg.is_visible("#p-cafes"))

    pg.locator(".g1 a").click()
    ok("galeria abre o visor", pg.evaluate("document.querySelector('.visor').open"))
    pg.keyboard.press("Escape")
    ok("Esc fecha o visor", not pg.evaluate("document.querySelector('.visor').open"))

    enviar = pg.locator(".formulario [type=submit]")
    enviar.click()
    ok("formulário vazio mostra 3 erros", pg.locator("[aria-invalid=true]").count() == 3)
    ok("foco vai ao primeiro erro", pg.evaluate("document.activeElement.id") == "nome")
    pg.fill("#nome", "Teste")
    pg.fill("#email", "errado@")
    pg.fill("#mensagem", "curta")
    enviar.click()
    ok("e-mail e mensagem inválidos são recusados", pg.locator("[aria-invalid=true]").count() == 2)
    pg.fill("#email", "teste@exemplo.com")
    pg.fill("#mensagem", "Mensagem de teste completa.")
    enviar.click()
    ok("envio válido avisa que é demonstração", "nada foi enviado" in pg.inner_text(".status"))
    ok("formulário é limpo", pg.input_value("#nome") == "")

    if AXE:
        revelar(pg)
        pg.add_script_tag(content=AXE.read_text())
        viol = pg.evaluate("async () => (await axe.run()).violations.map(v => ({id: v.id, impacto: v.impact, alvos: v.nodes.slice(0,3).map(n => n.target.join(' '))}))")
        ok("axe-core sem violações (1280px)", not viol, json.dumps(viol, ensure_ascii=False))
    pg.close()

    pg = nav.new_page(viewport={"width": 360, "height": 780}, has_touch=True, reduced_motion="reduce")
    pg.goto(URL, wait_until="networkidle")
    botao = pg.locator(".menu-botao")
    botao.tap()
    ok("menu móvel abre", pg.is_visible("#menu a >> nth=0") and botao.get_attribute("aria-expanded") == "true")
    pg.screenshot(path=str(SHOTS / "menu-360.png"))
    if AXE:
        pg.add_script_tag(content=AXE.read_text())
        ids = pg.evaluate("async () => (await axe.run()).violations.map(v => v.id)")
        ok("axe-core sem violações (360px, menu aberto)", not ids, str(ids))
    pg.keyboard.press("Escape")
    ok("Esc fecha o menu e devolve o foco", botao.get_attribute("aria-expanded") == "false" and pg.evaluate("document.activeElement.className") == "menu-botao")
    botao.tap()
    pg.locator("#menu a", has_text="Cardápio").tap()
    pg.wait_for_timeout(300)
    topo = pg.evaluate("document.querySelector('#cardapio').getBoundingClientRect().top")
    ok("link do menu navega e fecha o menu", not pg.is_visible("#menu") and abs(topo - 72) < 40, f"top={topo:.0f}")
    pg.close()

    pg = nav.new_page(viewport={"width": 360, "height": 780}, java_script_enabled=False)
    pg.goto(URL, wait_until="networkidle")
    ok("sem JavaScript: menu e os três cardápios visíveis",
       pg.is_visible("#menu") and all(pg.is_visible(i) for i in ["#p-cafes", "#p-gelados", "#p-mesa"]))
    nav.close()

servidor.shutdown()
peso = sum(f.stat().st_size for d in ("index.html", "css", "js", "assets") for f in ([RAIZ / d] if (RAIZ / d).is_file() else (RAIZ / d).rglob("*"))
           if f.is_file() and f.name != "og.png" and f.suffix != ".txt")
ok("peso total abaixo de 1,5 MB", peso < 1_500_000, f"{peso/1024:.0f} KB")

for nome, passou, det in resultados:
    print("PASSOU" if passou else "FALHOU", "|", nome, "|", det if (not passou or "peso" in nome) else "")
print(f"{sum(r[1] for r in resultados)}/{len(resultados)}")
sys.exit(0 if all(r[1] for r in resultados) else 1)
