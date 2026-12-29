"""Captura apenas a demonstração local, sem usar perfil, contas ou rede."""
from pathlib import Path

from playwright.sync_api import sync_playwright


BASE = Path(__file__).resolve().parent
IMAGES = BASE / "imagens"


def main():
    IMAGES.mkdir(exist_ok=True)
    with sync_playwright() as engine:
        browser = engine.chromium.launch()
        page = browser.new_page(viewport={"width": 1480, "height": 865}, offline=True)
        errors = []
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.goto((BASE / "index.html").as_uri())
        for i in range(1, 10):
            label = f"{i:02d}"
            page.locator(f'nav a[href="#{label}"]').click()
            page.wait_for_function("id => document.querySelector('#id').textContent.endsWith(id)", arg=label, timeout=4500)
            assert not errors, errors
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
            assert page.evaluate("[...document.querySelectorAll('.tab')].every(el=>el.scrollWidth<=el.clientWidth+1)"), label
            page.screenshot(path=IMAGES / f"{label}.png", full_page=True)
            print(label, page.locator("h1").text_content(), page.evaluate("document.documentElement.scrollHeight"))
            if i == 2:
                page.locator('[data-action="page"][data-i="1"]').click()
                slider = page.locator('[data-key="refund"]')
                slider.fill("12")
                assert "R$ 27.600" in page.locator("#result").inner_text()
                page.screenshot(path=IMAGES / "02-simulador.png", full_page=True)
        browser.close()


if __name__ == "__main__":
    main()
