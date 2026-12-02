#!/usr/bin/env python3
"""Render the Totally Gifted clips: story 1080x1920 (vertical) and 1920x1080 (horizontal), 6.5 s, 30 fps.
Deterministic: every CSS animation is paused and seeked frame by frame, then ffmpeg encodes H.264.
Usage: python3 _templates/wand_willow_clips.py
"""
import asyncio, pathlib, subprocess, shutil, os
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "wand-willow-gifted" / "index.html"
OUT = ROOT / "wand-willow-gifted" / "clips"
FONTS = ROOT / "node_modules" / "@fontsource"
FPS, SECONDS = 30, 6.5
SPEED = 1.55      # page animation time runs this much faster in the clip
END_IN = 4.0      # clip seconds   # end card fades up here

def font_css():
    css = []
    for w, st in [(400,"normal"),(400,"italic"),(500,"normal"),(500,"italic"),(600,"normal"),(600,"italic")]:
        css.append(f"@font-face{{font-family:'Cormorant Garamond';font-weight:{w};font-style:{st};src:url('file://{FONTS}/cormorant-garamond/files/cormorant-garamond-latin-{w}-{st}.woff2') format('woff2');}}")
    for w in (400,500):
        css.append(f"@font-face{{font-family:'Jost';font-weight:{w};font-style:normal;src:url('file://{FONTS}/jost/files/jost-latin-{w}-normal.woff2') format('woff2');}}")
    return "\n".join(css)

# Clip layout: the page's own hero + title block, framed for video, with an end card.
CLIP_CSS = """
  body { padding: 0 !important; overflow: hidden; }
  .drift { display: block; }
  .wrap { max-width: none; width: var(--cardw); margin: 0 auto; transform-origin: top center; }
  .rsvp, .foot, .credit, .actions, .strip, .note { display: none !important; }
  .frame { padding-bottom: 28px; }
  .endcard { position: fixed; left: 0; right: 0; bottom: var(--endbottom, 0px); text-align: center; z-index: 5; pointer-events: none;
    padding: 26px 24px; color: #FBF6F2; font-family: var(--body); opacity: 0; }
  .endcard .t { font-family: var(--display); font-style: italic; font-size: 60px; line-height: 1.05; margin: 0 0 22px; }
  .endcard .s { font-size: 22px; letter-spacing: .24em; text-transform: uppercase; margin: 0; color: #C3CBE8; }
  .endcard .rule { width: 90px; height: 1px; background: #7B8BE0; margin: 0 auto 20px; opacity: .8; }
  @media (prefers-reduced-motion: no-preference) { .endcard { animation: endin 1.2s ease-out var(--endin) both; } }
  @keyframes endin { from { opacity: 0; transform: translateY(14px) } to { opacity: 1; transform: none } }
"""
END_HTML = '<div class="endcard"><p class="t">Totally Gifted · Thursday, December 10</p><div class="rule"></div><p class="s">Reserve your seat · link in bio</p></div>'

LAYOUTS = {
    # name: (width, height, card width px, zoom)
    "story": (1080, 1920, 1010, 1.0),
    "wide":  (1920, 1080, 1480, 1.0),
}

async def render(name, w, h, cardw):
    frames = OUT / f"_frames_{name}"
    if frames.exists(): shutil.rmtree(frames)
    frames.mkdir(parents=True)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
        ctx = await b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1)
        await ctx.route("**/fonts.googleapis.com/**", lambda r: r.fulfill(status=200, content_type="text/css", body=font_css()))
        await ctx.route("**/googletagmanager.com/**", lambda r: r.fulfill(status=200, content_type="text/javascript", body=""))
        pg = await ctx.new_page()
        await pg.goto("file://" + str(PAGE))
        await pg.add_style_tag(content=CLIP_CSS + f":root{{--cardw:{cardw}px;--endin:{END_IN*SPEED}s}}")
        await pg.evaluate("(h) => { document.body.insertAdjacentHTML('beforeend', h); }", END_HTML)
        if name == "wide":
            # landscape: hero left, text right — restyle the card into two columns
            await pg.add_style_tag(content="""
              .frame { display: grid; grid-template-columns: 1fr 1fr; column-gap: 36px; align-items: center; padding: 34px 44px 34px; text-align: left; }
              .herowrap { grid-row: 1 / span 7; margin: 0; max-width: none; }
              .eyebrow, .sub, h1, .orn, .when, .where { text-align: left; }
              .orn { justify-content: flex-start; margin: 14px 0 12px; }
              h1 { font-size: 60px; } .when { font-size: 24px; } .where { font-size: 20px; }
              .wrap { margin-top: 64px; } :root { --endbottom: 110px; }
              .frame { padding: 40px 56px; column-gap: 48px; }
              h1 { font-size: 92px; } .when { font-size: 34px; } .where { font-size: 28px; } .sub { font-size: 30px; } .eyebrow { font-size: 17px; }
              .endcard .t { font-size: 46px; margin-bottom: 16px; } .endcard .s { font-size: 18px; } .endcard .rule { margin-bottom: 14px; }
            """)
        else:
            await pg.add_style_tag(content=".wrap { margin-top: 230px; } :root { --endbottom: 190px; } h1 { font-size: 72px; } .when { font-size: 26px; } .where { font-size: 22px; } .sub { font-size: 24px; } .eyebrow { font-size: 14px; } .herowrap { max-width: none; }")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(300)
        await pg.evaluate("() => document.getAnimations({subtree:true}).forEach(a => a.pause())")
        if os.environ.get("TEST"):
            for t in (4.6, 12.0):
                await pg.evaluate("(t) => document.getAnimations({subtree:true}).forEach(a => { a.currentTime = t*1000; })", t)
                await pg.screenshot(path=str(OUT / f"test-{name}-{t}.png"))
            await b.close(); return
        n = int(FPS * SECONDS)
        for i in range(n):
            t = i / FPS * SPEED
            await pg.evaluate("(t) => document.getAnimations({subtree:true}).forEach(a => { a.currentTime = t*1000; })", t)
            await pg.screenshot(path=str(frames / f"f{i:04d}.png"))
        await b.close()
    out = OUT / f"wand-willow-gifted-{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(frames / "f%04d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-movflags", "+faststart", str(out)], check=True)
    shutil.rmtree(frames)
    print("wrote", out, f"{out.stat().st_size/1e6:.1f} MB")

async def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (w, h, cardw, _) in LAYOUTS.items():
        await render(name, w, h, cardw)

if __name__ == "__main__":
    asyncio.run(main())
