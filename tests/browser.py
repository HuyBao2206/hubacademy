"""Run from the repository root after building. Playwright is only needed for QA."""
import json
import tempfile
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright, expect


class Static(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def translate_path(self, path):
        # Serve only dist at a project subpath, as on GitHub Pages.
        return super().translate_path(path.replace('/hubacademy/', '/dist/', 1))


def check(browser, url, tmp):
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.set_default_timeout(6000)
    find = page.locator
    for width in [320, 390, 768, 1024, 1440]:
        page.set_viewport_size(dict(width=width, height=840))
        for slug in ['index', 'thu-vien', 'tu-duy', 'bang-chung', 'tuong-quan',
                     'chi-phi-co-hoi', 'thuat-ngu', 'da-luu', 'tim-kiem']:
            page.goto(url+slug+'.html')
            if slug in ('thuat-ngu','tim-kiem','da-luu'):
                expect(find('#count')).not_to_be_empty()
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), (slug,width)
        if width == 320:
            find('#menu').click()
            find('#nav a[href="thu-vien.html"]').click()
            find('.fields a[href="tu-duy.html"]').click()
            find('.chapter h2 a').click()
            find('.card h3 a').first.click()
            expect(find('.prose')).to_be_visible()
    page.goto(url)
    find('input[type=search]').fill('chi phi co hoi')
    find('.search button').click()
    find('#results h2 a[href="chi-phi-co-hoi.html"]').click()
    find('[data-save]').click()
    find('#annotate').click()
    find('textarea').fill('Ghi chú <b>riêng</b>')
    page.keyboard.press('Escape')
    find('#theme').click()
    find('#settings').click()
    find('#font').press('ArrowRight')
    with page.expect_download() as download:
        find('#backup').click()
    backup = tmp/'backup.json'
    download.value.save_as(backup)
    raw = json.loads(backup.read_text())
    assert raw['mode']=='dark' and raw['font']==20 and raw['books']['chi-phi-co-hoi']['saved']
    find('#file').set_input_files(dict(name='bad.json', mimeType='application/json', buffer=b'{}'))
    expect(find('#notice')).to_contain_text('Không thể nhập')
    page.keyboard.press('Escape')
    find('.product input').press('ArrowRight')
    expect(find('.product output')).to_contain_text('1.200.000')
    scroll = page.evaluate('scrollY')
    assert scroll > 0
    page.goto(url)
    find('#resume a').click()
    page.wait_for_function('y => Math.abs(scrollY-y)<5',arg=scroll)
    find('.reflect summary').click()
    expect(find('.reflect p')).to_be_visible()
    page.goto(url+'da-luu.html')
    expect(find('blockquote')).to_have_text('Ghi chú <b>riêng</b>')
    find('#results button').click()
    find('#settings').click()
    page.once('dialog', lambda d:d.accept())
    with page.expect_navigation():
        find('#file').set_input_files(backup)
    expect(find('#results button')).to_have_attribute('aria-pressed','true')
    page.goto(url+'tuong-quan.html')
    find('.quiz button[data-correct=true]').click()
    expect(find('.quiz output')).to_contain_text('Đúng')
    assert not errors, errors
    print('Chromium OK')


if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1',0), Static) as server, tempfile.TemporaryDirectory() as tmp:
        Thread(target=server.serve_forever,daemon=True).start()
        try:
            with sync_playwright() as p:
                check(p.chromium.launch(), f'http://127.0.0.1:{server.server_port}/hubacademy/', Path(tmp))
        finally:
            server.shutdown()
