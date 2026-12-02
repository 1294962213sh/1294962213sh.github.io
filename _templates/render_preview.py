#!/usr/bin/env python3
"""Screenshot the page at phone width (with local fonts) at a few moments of the animation.
Usage: python3 _templates/render_preview.py wand-willow-gifted/index.html out_prefix [times...]"""
import sys, pathlib, asyncio
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / "node_modules" / "@fontsource"
def font_css():
    css = []
    for w, st in [(400,"normal"),(400,"italic"),(500,"normal"),(500,"italic"),(600,"normal"),(600,"italic")]:
        css.append(f"@font-face{{font-family:'Cormorant Garamond';font-weight:{w};font-style:{st};src:url('file://{FONTS}/cormorant-garamond/files/cormorant-garamond-latin-{w}-{st}.woff2') format('woff2');}}")
    for w in (400,500):
        css.append(f"@font-face{{font-family:'Jost';font-weight:{w};font-style:normal;src:url('file://{FONTS}/jost/files/jost-latin-{w}-normal.woff2') format('woff2');}}")
    return "\n".join(css)

async def main(page_path, prefix, times, width=int(__import__("os").environ.get("W","430")), full=True):
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
        ctx = await b.new_context(viewport={"width": width, "height": 900}, device_scale_factor=2)
        await ctx.route("**/fonts.googleapis.com/**", lambda r: r.fulfill(status=200, content_type="text/css", body=font_css()))
        await ctx.route("**/googletagmanager.com/**", lambda r: r.fulfill(status=200, content_type="text/javascript", body=""))
        pg = await ctx.new_page()
        await pg.goto("file://" + str(pathlib.Path(page_path).resolve()))
        # pause all animations and seek
        await pg.evaluate("document.fonts.ready")
        await pg.evaluate("""() => { document.getAnimations({subtree:true}).forEach(a => a.pause()); }""")
        for t in times:
            await pg.evaluate("""(t) => { document.getAnimations({subtree:true}).forEach(a => { a.currentTime = t*1000; }); }""", t)
            await pg.wait_for_timeout(150)
            out = f"{prefix}-{t:04.1f}s.png"
            await pg.screenshot(path=out, full_page=full)
            print("wrote", out)
        await b.close()

if __name__ == "__main__":
    page_path, prefix = sys.argv[1], sys.argv[2]
    times = [float(x) for x in sys.argv[3:]] or [12.0]
    asyncio.run(main(page_path, prefix, times))
