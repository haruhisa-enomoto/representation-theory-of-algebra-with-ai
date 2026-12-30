"""Exercise the standalone explorer in Chromium, including CDN MathJax rendering.

Run with: uv run --with playwright python experiments/g-fan-classification/check_html_explorer.py
Use --browser to select an existing Chromium executable if no cached browser
is available. This checks presentation behavior, not mathematical correctness.
"""

import argparse
import asyncio
import json
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[2]


async def check(browser_path):
    scratch = ROOT / ".research-scratch/g-fan-classification/html"
    scratch.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=str(browser_path), args=["--no-sandbox"])
        page = await browser.new_page(viewport={"width": 1440, "height": 1050})
        errors, requests = [], []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("request", lambda r: requests.append(r.url))
        await page.goto((ROOT / "results/g-fan-classification/rank-four-explorer.html").as_uri())
        await page.wait_for_function("window.MathJax?.startup?.document !== undefined")
        await page.evaluate("MathJax.startup.promise")
        assert await page.locator(".formula mjx-container").count() == 3
        assert await page.locator("#algebra mjx-container").count() > 0
        assert await page.locator("#casetitle").inner_text() == "Class #389"
        await page.screenshot(path=str(scratch / "top.png"))
        await page.locator("#kind").select_option("connected")
        assert "307 classes" in await page.locator("#filtercount").inner_text()
        await page.locator("#kind").select_option("decomposable")
        assert "88 classes" in await page.locator("#filtercount").inner_text()
        await page.locator("#kind").select_option("all")
        await page.locator("#search").fill("389")
        assert await page.locator("#catalog button").count() == 1
        await page.locator("#catalog button").click()
        await page.locator("#search").fill("")
        for number in [1, 2, 70, 389, 395]:
            await page.evaluate("n => selectClass(n)", number)
            await page.evaluate("mathQueue")
            assert await page.locator("#neighbors button").count() == 4
            assert await page.locator("#neighbors mjx-container").count() == 4
            assert await page.locator("#witnesses mjx-container").count() >= 8
            assert await page.locator("#witnesses article").count() == 4
            await page.locator("#tab-mutation").click()
            expected = await page.evaluate("state.cones.length")
            assert await page.locator("#graph circle").count() == expected
            before = await page.evaluate("state.cone")
            await page.locator("#neighbors button").first.click()
            await page.evaluate("mathQueue")
            assert await page.locator("#neighbors mjx-container").count() == 4
            assert await page.evaluate("state.cone") != before
            await page.locator("#tab-rays").click()
            assert await page.locator("#raytable tr.selected").count() == 4
            await page.locator("#tab-corners").click()
            assert await page.locator("#corners canvas").count() == 4
        await page.evaluate("selectClass(70)")
        assert "ambient quiver" in await page.locator("#algebra").inner_text()
        assert "occupy coordinates" in await page.locator("#algebra").inner_text()
        await page.evaluate("selectClass(1)")
        canvas = page.locator("#corners canvas").first
        await canvas.scroll_into_view_if_needed()
        box = await canvas.bounding_box()
        angle = await page.evaluate("state.views[0].ry")
        await page.mouse.move(box["x"] + 80, box["y"] + 80)
        await page.mouse.down()
        await page.mouse.move(box["x"] + 130, box["y"] + 100, steps=5)
        await page.mouse.up()
        assert await page.evaluate("state.views[0].ry") != angle
        await page.screenshot(path=str(scratch / "corners.png"))
        await page.locator("#tab-mutation").click()
        await page.locator("#graph").scroll_into_view_if_needed()
        await page.screenshot(path=str(scratch / "mutation.png"))
        async with page.expect_download() as info:
            await page.locator("#downloadcase").click()
        download = await info.value
        saved = scratch / download.suggested_filename
        await download.save_as(saved)
        assert json.loads(saved.read_text())["class"]["number"] == 1
        # Every connected displayed ray must match a supplied witness or −e_i.
        transported = await page.evaluate("""() => {
          let checked=0;
          for(const r of rows.filter(r=>r.kind==='connected')){
            const witnesses=new Set(DATA.witnesses[r.number].strings.map(w=>key(w.g_vector)));
            for(const v of toAlgebra(r)){
              const negative=v.some((x,j)=>x===-1&&v.every((y,k)=>k===j||y===0));
              if(!negative&&!witnesses.has(key(v)))throw Error('Witness coordinate mismatch in '+r.number);
              checked++;
            }
          }
          return checked;
        }""")
        await page.set_viewport_size({"width": 390, "height": 844})
        await page.evaluate("selectClass(389);setView('corners')")
        await page.evaluate("mathQueue")
        await page.locator("#corners").scroll_into_view_if_needed()
        assert not await page.evaluate("document.documentElement.scrollWidth > innerWidth")
        await page.screenshot(path=str(scratch / "mobile.png"))
        assert not errors, errors
        assert await page.locator('[data-mml-node="merror"]').count() == 0
        remote = [r for r in requests if r.startswith(("http:", "https:"))]
        assert remote and all(r.startswith("https://cdn.jsdelivr.net/npm/mathjax@3.2.2/") for r in remote), remote
        print(json.dumps({"result": "passed", "connected_rays_matched": transported,
                          "page_errors": errors, "external_requests": remote,
                          "screenshots": str(scratch)}, indent=2))
        await browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser", type=Path)
    args = parser.parse_args()
    candidates = sorted((Path.home() / ".cache/ms-playwright").glob(
        "chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell"))
    browser_path = args.browser or (candidates[-1] if candidates else None)
    if browser_path is None:
        parser.error("Supply --browser with an installed Chromium executable")
    asyncio.run(check(browser_path))
