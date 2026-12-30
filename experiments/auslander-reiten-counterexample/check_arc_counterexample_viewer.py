"""Exercise the offline viewer in Chromium, without computing new algebra.

Run: uv run --with playwright python experiments/auslander-reiten-counterexample/check_arc_counterexample_viewer.py
Optional --browser selects an installed Chromium executable.
"""
import argparse
import asyncio
import json
from pathlib import Path
import xml.etree.ElementTree as ET

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[2]


async def check(browser_path):
    scratch = ROOT / '.research-scratch/auslander-reiten-counterexample/viewer'
    scratch.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=str(browser_path), args=['--no-sandbox'])
        page = await browser.new_page(viewport={'width': 1536, 'height': 1050}, color_scheme='dark')
        errors, requests = [], []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('request', lambda r: requests.append(r.url))
        await page.goto((ROOT / 'results/auslander-reiten-counterexample/arc-counterexample-viewer.html').as_uri())
        await page.wait_for_selector('[data-node="U3"]')
        assert await page.locator('[data-node]').count() == 8
        assert await page.locator('[data-edge]').count() == 18
        assert await page.locator('.object-title').inner_text() == 'b15'
        assert 'e(L3,7)' in await page.locator('#action-output').inner_text()
        await page.screenshot(path=str(scratch / 'witness.png'), full_page=True)

        # Theme affects the UI and SVG internals, persists on reload, and can
        # follow live system changes without overriding an explicit preference.
        assert await page.locator('#theme-select').input_value() == 'system'
        assert await page.locator('html').get_attribute('data-theme') == 'dark'
        dark_fill = await page.locator('[data-node="L0"] .vertex-ring').get_attribute('fill')
        await page.locator('#theme-select').select_option('light')
        assert await page.locator('html').get_attribute('data-theme') == 'light'
        light_fill = await page.locator('[data-node="L0"] .vertex-ring').get_attribute('fill')
        assert light_fill != dark_fill
        await page.screenshot(path=str(scratch / 'witness-light.png'), full_page=True, animations='disabled')
        await page.locator('#theme-select').select_option('dark')
        await page.emulate_media(color_scheme='light')
        assert await page.locator('html').get_attribute('data-theme') == 'dark'
        await page.reload()
        assert await page.locator('#theme-select').input_value() == 'dark'
        assert await page.locator('html').get_attribute('data-theme') == 'dark'
        await page.locator('#theme-select').select_option('system')
        assert await page.locator('html').get_attribute('data-theme') == 'light'
        await page.emulate_media(color_scheme='dark')
        await page.wait_for_function("document.documentElement.dataset.theme === 'dark'")
        await page.emulate_media(color_scheme='light')
        await page.wait_for_function("document.documentElement.dataset.theme === 'light'")
        await page.locator('#theme-select').select_option('light')

        # A genuine pointer drag, followed by reset and a keyboard move.
        before = await page.evaluate('state.positions.L0.slice()')
        node = page.locator('[data-node="L0"] .vertex-ring')
        box = await node.bounding_box()
        x, y = box['x'] + box['width'] / 2, box['y'] + box['height'] / 2
        await page.mouse.move(x, y)
        await page.mouse.down()
        await page.mouse.move(x + 38, y + 23, steps=5)
        await page.mouse.up()
        assert await page.evaluate('state.positions.L0[0]') > before[0] + 10
        await page.locator('#reset-layout').click()
        assert await page.evaluate('state.positions.L0') == before
        await page.locator('[data-node="L0"]').focus()
        await page.keyboard.press('ArrowRight')
        assert await page.evaluate('state.positions.L0[0]') == before[0] + 8
        await page.locator('#reset-layout').click()
        await page.locator('#zoom-in').click()
        assert await page.evaluate('state.camera.z') > 1
        await page.locator('#reset-layout').click()

        # The algebra orientation and module-action orientation are distinct.
        module_path = await page.locator('[data-edge="b15"] path').first.get_attribute('d')
        await page.locator('#mode-algebra').click()
        assert await page.locator('[data-edge]').count() == 43
        algebra_path = await page.locator('[data-edge="b15"] path').first.get_attribute('d')
        assert module_path != algebra_path
        assert await page.locator('#only-nonzero').is_disabled()
        await page.locator('#overview').click()
        assert await page.locator('.object-title').inner_text() == 'Λ & Z'
        assert await page.locator('[data-edge]').count() == 43
        await page.screenshot(path=str(scratch / 'algebra.png'), full_page=True)

        await page.locator('#tour-relation').click()
        assert await page.locator('.object-title').inner_text() == 'R2'
        assert await page.locator('#relation-output').inner_text() == '0 ✓'
        terms = await page.locator('.term-image').all_inner_texts()
        assert terms == ['−1/2·e(L0,9) − 1/2·e(L0,10)', '1/2·e(L0,9) + 1/2·e(L0,10)'], terms
        await page.screenshot(path=str(scratch / 'relation.png'), full_page=True)
        await page.locator('#tour-loop').click()
        assert '1/2·e(L0,2)' in await page.locator('#action-output').inner_text()
        await page.locator('.matrix-cell[data-row="9"][data-col="4"]').click()
        assert '−1/4·e(L0,9)' in await page.locator('#action-output').inner_text()
        assert await page.locator('#basis-index').input_value() == '4'
        await page.locator('summary').first.click()
        assert await page.locator('.sparse-table tbody tr').count() == 36

        # Search, zero spaces, layer filters, and selection from the catalog.
        await page.locator('#search').fill('u11')
        assert await page.locator('.catalog-item').count() == 1
        await page.locator('.catalog-item').click()
        assert await page.locator('#action-output').inner_text() == 'u11 · e(U3,1) = 0'
        assert not await page.locator('#only-nonzero').is_checked()
        await page.locator('[data-v="U0"]').click()
        assert 'zero vector space' in await page.locator('#inspector').inner_text()
        await page.locator('#layer').select_option('B')
        assert await page.locator('[data-edge]').count() == 17
        await page.locator('#clear-search').click()
        await page.locator('#tour-bridge').click()

        # Downloaded data retain every coefficient; SVG is valid standalone XML.
        async with page.expect_download() as info:
            await page.locator('#save-data').click()
        download = await info.value
        path = scratch / download.suggested_filename
        await download.save_as(path)
        data = json.loads(path.read_text())
        assert len(data['arrows']) == 43 and len(data['relations']) == 106
        assert sum(len(a['entries']) for a in data['arrows']) == 439
        async with page.expect_download() as info:
            await page.locator('#save-svg').click()
        download = await info.value
        path = scratch / download.suggested_filename
        await download.save_as(path)
        svg = ET.fromstring(path.read_text())
        assert svg.tag == '{http://www.w3.org/2000/svg}svg'
        assert svg.attrib['data-theme'] == 'light'
        assert svg.find('{http://www.w3.org/2000/svg}rect').attrib['fill'] == '#f6f9fd'
        await page.locator('#theme-select').select_option('dark')
        async with page.expect_download() as info:
            await page.locator('#save-svg').click()
        download = await info.value
        dark_svg = scratch / 'arc-quiver-dark.svg'
        await download.save_as(dark_svg)
        svg = ET.fromstring(dark_svg.read_text())
        assert svg.attrib['data-theme'] == 'dark'
        assert svg.find('{http://www.w3.org/2000/svg}rect').attrib['fill'] == '#101a2c'
        await page.locator('#theme-select').select_option('light')

        # Check the UI's exact-fraction replay against all already-certified
        # relations and basis vectors. This is a display/arithmetic regression
        # test, not a substitute for the QPA certificate or the ARC proof.
        replayed = await page.evaluate('''() => {
          let count=0;
          for(const r of DATA.relations){
            for(let col=1;col<=V.get(r.target).dimension;col++){
              if(relationImage(r,col).size)throw Error('Nonzero displayed relation '+r.id+' at '+col);
              count++;
            }
          }
          return count;
        }''')
        await page.locator('#about-open').click()
        assert await page.locator('#about').is_visible()
        assert 'not independently audited' in await page.locator('#about').inner_text()
        await page.keyboard.press('Escape')
        assert not await page.locator('#about').is_visible()

        await page.set_viewport_size({'width': 390, 'height': 844})
        await page.locator('#tour-relation').click()
        assert not await page.evaluate('document.documentElement.scrollWidth > innerWidth')
        await page.screenshot(path=str(scratch / 'mobile.png'), full_page=True)
        await page.locator('#theme-select').select_option('dark')
        assert not await page.evaluate('document.documentElement.scrollWidth > innerWidth')
        await page.screenshot(path=str(scratch / 'mobile-dark.png'), full_page=True, animations='disabled')
        assert not errors, errors
        remote = [r for r in requests if r.startswith(('http:', 'https:'))]
        assert not remote, remote
        print(json.dumps({'result': 'passed', 'page_errors': errors, 'external_requests': remote,
                          'relation_basis_replays': replayed, 'screenshots': str(scratch)}, indent=2))
        await browser.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--browser', type=Path)
    args = parser.parse_args()
    candidates = sorted((Path.home() / '.cache/ms-playwright').glob('chromium-*/chrome-linux64/chrome'))
    browser_path = args.browser or (candidates[-1] if candidates else None)
    if browser_path is None:
        parser.error('Supply --browser with an installed Chromium executable')
    asyncio.run(check(browser_path))
