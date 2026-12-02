#!/usr/bin/env python3
"""Wand & Willow Events · Totally Gifted — builds wand-willow-gifted/index.html.

Run:  python3 _templates/build_wand_willow.py
Edit the EVENT dict below (or the EVENT block at the bottom of the generated page).
The hero is a top-down "make & take" gifting table that builds itself: eucalyptus paints in,
string lights warm up one by one, a ribbon unspools across the gift box and a bow blooms,
herbs sprinkle into the scrub jar, the gift tag swings while a line writes itself on it.
"""
import math, random, html, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "wand-willow-gifted" / "index.html"

EVENT = {
    "title": "Totally Gifted",
    "subtitle": "A make &amp; take holiday gifting evening",
    "eyebrow": "Wand &amp; Willow Events",
    "sub": "with Lightcraft Studio",
    "start": "2026-12-10T18:30:00",
    "end": "2026-12-10T20:30:00",
    "tz": "America/New_York",
    "dateLabel": "Thursday, December 10 · 6:30–8:30 pm",
    "address": "Wand & Willow Events, 855 Bloomfield Ave Unit 300, Glen Ridge, NJ 07028",
    "addressDisplay": "855 Bloomfield Avenue, Unit 300<br>Glen Ridge, New Jersey",
    "details": "Blend a ritual scrub for someone you love and write them a handcrafted card while you sip something festive. We wrap it; you leave with a gift ready to give.",
    "bookUrl": "https://wandandwillowevents.com/registration-totally-gifted/",
    "bookLabel": "Reserve your seat",
    "price": "<b>$95</b> per guest",
    "includes": [
        "Blend your own 8&nbsp;oz ritual scrub",
        "Quill or watercolor a holiday card",
        "Light bites and a festive drink",
        "We wrap it, ready to give",
    ],
    "hint": "Space is limited · registration required",
    "analyticsId": "G-YLN4RCBGCY",
    "siteName": "Wand & Willow Events",
    "ogDescription": "A make & take holiday gifting evening in Glen Ridge with Lightcraft Studio: blend a ritual scrub, handcraft a card, leave with a gift ready to give. Thu Dec 10, 6:30–8:30 pm.",
}

R = random.Random(1210)
def f(x, n=2): return f"{x:.{n}f}".rstrip("0").rstrip(".") if n else f"{x:.0f}"

# ---------------------------------------------------------------- palette (from the reel: periwinkle on blush, warm lights, blue eucalyptus)
BLUSH = ["#F7EBE8", "#F2E1DE", "#ECD6D4"]
EUC = ["#6F7FBF", "#8A98CF", "#A9B4DE", "#C3CBE8", "#5E6DB0"]
STEM = "#5A68A8"
NAVY = "#1F2A6B"; NAVY2 = "#2B378A"
PERI = "#7B8BE0"; PERI_D = "#5C6CD6"; PERI_L = "#A9B4EC"
IVORY = "#FBF6F0"; IVORY_D = "#E9DED3"
GOLD = "#F3D59C"; GOLD_D = "#D9B26A"
SHADOW = "#3A3560"

def leaf_sprig(stem_pts, n, start_delay, side_sign=1, cls="sprig"):
    """A stem (cubic path) with eucalyptus leaves alternating left/right, painted in dab by dab."""
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = stem_pts
    def pt(t):
        mt = 1 - t
        x = mt**3*x0 + 3*mt*mt*t*x1 + 3*mt*t*t*x2 + t**3*x3
        y = mt**3*y0 + 3*mt*mt*t*y1 + 3*mt*t*t*y2 + t**3*y3
        dx = 3*mt*mt*(x1-x0) + 6*mt*t*(x2-x1) + 3*t*t*(x3-x2)
        dy = 3*mt*mt*(y1-y0) + 6*mt*t*(y2-y1) + 3*t*t*(y3-y2)
        return x, y, math.degrees(math.atan2(dy, dx))
    out = [f'<g class="{cls}"><path d="M{f(x0)} {f(y0)} C{f(x1)} {f(y1)} {f(x2)} {f(y2)} {f(x3)} {f(y3)}" fill="none" stroke="{STEM}" stroke-width="1.2" stroke-linecap="round"/>']
    for i in range(n):
        t = 0.12 + 0.82 * i / max(1, n-1)
        x, y, ang = pt(t)
        for side in (1, -1):
            if i == n-1 and side == -1: break
            a = ang + side * R.uniform(48, 72) + R.uniform(-6, 6)
            rx = R.uniform(7.5, 10.5) * (1 - 0.35 * t); ry = rx * R.uniform(0.62, 0.74)
            col = R.choice(EUC); soft = R.choice(EUC)
            d = start_delay + i * 0.07 + (0.035 if side == -1 else 0)
            # leaf = soft blurred dab underneath + sharp leaf on top + midrib
            out.append(
                f'<g class="leaf" style="animation-delay:{f(d)}s">'
                f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx*1.1)}" ry="{f(ry*1.15)}" transform="translate({f(rx*math.cos(math.radians(a))*0.9)} {f(rx*math.sin(math.radians(a))*0.9)}) rotate({f(a)} {f(x)} {f(y)})" fill="{soft}" fill-opacity=".4" filter="url(#soft2)"/>'
                f'<ellipse cx="{f(rx)}" cy="0" rx="{f(rx)}" ry="{f(ry)}" transform="translate({f(x)} {f(y)}) rotate({f(a)})" fill="{col}" fill-opacity=".92"/>'
                f'<path d="M1.5 0 L{f(rx*1.85)} 0" transform="translate({f(x)} {f(y)}) rotate({f(a)})" stroke="{STEM}" stroke-width=".5" stroke-opacity=".55"/>'
                f'</g>')
    out.append('</g>')
    return "".join(out)

def spiral(cx, cy, turns=2.6, a=0.6, b=1.05, step=0.25):
    pts = []
    t = 0.0
    while t <= turns * 2 * math.pi:
        r = a + b * t
        pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
        t += step
    return "M" + " L".join(f"{f(x)} {f(y)}" for x, y in pts)

def sparkle(cx, cy, s, cls, delay, dur):
    return (f'<g class="{cls}" style="animation-delay:{f(delay)}s;animation-duration:{f(dur)}s">'
            f'<path d="M{f(cx)} {f(cy-s)} Q{f(cx)} {f(cy)} {f(cx+s)} {f(cy)} Q{f(cx)} {f(cy)} {f(cx)} {f(cy+s)} Q{f(cx)} {f(cy)} {f(cx-s)} {f(cy)} Q{f(cx)} {f(cy)} {f(cx)} {f(cy-s)} Z" fill="{GOLD}"/></g>')

def gift_box(x, y, w, h, rot, paper, paper_edge, ribbon, cls, delay, ribbon_cls=None, rib_w=7, with_bands=True):
    """Top-down wrapped box. Ribbon bands as draw-in strokes, bow blooms on top (added separately for the main box)."""
    s = [f'<g class="{cls}" style="animation-delay:{f(delay)}s"><g transform="translate({f(x)} {f(y)}) rotate({f(rot)})">']
    s.append(f'<rect x="{f(-w/2+3)}" y="{f(-h/2+5)}" width="{f(w)}" height="{f(h)}" rx="3" fill="{SHADOW}" fill-opacity=".28" filter="url(#soft)"/>')
    s.append(f'<rect x="{f(-w/2)}" y="{f(-h/2)}" width="{f(w)}" height="{f(h)}" rx="2.5" fill="{paper}"/>')
    s.append(f'<rect x="{f(-w/2)}" y="{f(-h/2)}" width="{f(w)}" height="{f(h)}" rx="2.5" fill="none" stroke="{paper_edge}" stroke-width=".8" stroke-opacity=".9"/>')
    s.append(f'<path d="M{f(-w/2+2)} {f(-h/2+2)} H{f(w/2-2)}" stroke="#FFFFFF" stroke-opacity=".35" stroke-width=".8"/>')
    if with_bands:
        rc = ribbon_cls or "rib"
        s.append(f'<path class="{rc} rib-h" pathLength="100" d="M{f(-w/2-1)} 0 H{f(w/2+1)}" stroke="{ribbon}" stroke-width="{rib_w}" fill="none"/>')
        s.append(f'<path class="{rc} rib-v" pathLength="100" d="M0 {f(-h/2-1)} V{f(h/2+1)}" stroke="{ribbon}" stroke-width="{rib_w}" fill="none"/>')
        s.append(f'<path class="{rc} rib-h" pathLength="100" d="M{f(-w/2-1)} {f(-rib_w/2+0.6)} H{f(w/2+1)}" stroke="#FFFFFF" stroke-opacity=".28" stroke-width=".7" fill="none"/>')
    s.append('</g></g>')
    return "".join(s)

def bow(x, y, rot, col, col_d, scale=1.0, cls="bow", delay=4.2):
    k = scale
    return (f'<g class="{cls}" style="animation-delay:{f(delay)}s, 6s"><g transform="translate({f(x)} {f(y)}) rotate({f(rot)}) scale({f(k)})">'
            f'<path d="M-2 -1 C-12 -16 -30 -12 -24 -3 C-20 3 -8 2 -2 -1 Z" fill="{col}"/>'
            f'<path d="M2 -1 C12 -16 30 -12 24 -3 C20 3 8 2 2 -1 Z" fill="{col}"/>'
            f'<path d="M-2 -1 C-10 -12 -24 -10 -21 -4" fill="none" stroke="#FFFFFF" stroke-opacity=".35" stroke-width=".8"/>'
            f'<path d="M2 -1 C10 -12 24 -10 21 -4" fill="none" stroke="#FFFFFF" stroke-opacity=".35" stroke-width=".8"/>'
            f'<path d="M-2 1 C-8 10 -14 16 -10 22 L-4 18 L-2 20 C-3 12 -2 6 0 2 Z" fill="{col_d}"/>'
            f'<path d="M2 1 C8 10 14 16 10 22 L4 18 L2 20 C3 12 2 6 0 2 Z" fill="{col_d}"/>'
            f'<ellipse cx="0" cy="0" rx="4.2" ry="3.4" fill="{col_d}"/>'
            f'<ellipse cx="-.8" cy="-.8" rx="2" ry="1.4" fill="#FFFFFF" fill-opacity=".3"/>'
            f'</g></g>')

def build_hero():
    W, H = 320, 236
    p = []
    p.append(f'<svg class="hero" viewBox="0 0 {W} {H}" aria-hidden="true" preserveAspectRatio="xMidYMid slice"><defs>'
             '<filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3"/></filter>'
             '<filter id="soft2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="1.6"/></filter>'
             '<filter id="glow" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="4.5"/></filter>'
             '<filter id="bokeh" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="2.2"/></filter>'
             '<filter id="brush" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.4" xChannelSelector="R" yChannelSelector="G"/></filter>'
             '<filter id="linen"><feTurbulence type="fractalNoise" baseFrequency=".55 .9" numOctaves="3" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .55 0 0 0 0 .45 0 0 0 0 .5 0 0 0 .09 0"/></filter>'
             f'<linearGradient id="linenG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BLUSH[0]}"/><stop offset=".55" stop-color="{BLUSH[1]}"/><stop offset="1" stop-color="{BLUSH[2]}"/></linearGradient>'
             '<radialGradient id="bulb" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#FFF7E2"/><stop offset=".55" stop-color="#FFE3A6"/><stop offset="1" stop-color="#E8B965"/></radialGradient>'
             '<radialGradient id="fizz" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#FBE9C2"/><stop offset=".7" stop-color="#F1D49A"/><stop offset="1" stop-color="#D9B46E"/></radialGradient>'
             '<radialGradient id="scrub" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#FBF3EA"/><stop offset=".8" stop-color="#EFE2D4"/><stop offset="1" stop-color="#DCCDBE"/></radialGradient>'
             '<radialGradient id="rim" cx=".5" cy=".5" r=".5"><stop offset=".84" stop-color="#F6F0E8" stop-opacity="0"/><stop offset=".92" stop-color="#CFC3B4" stop-opacity=".6"/><stop offset="1" stop-color="#B7A897" stop-opacity=".9"/></radialGradient>'
             f'<linearGradient id="goldG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6E2B4"/><stop offset=".5" stop-color="{GOLD_D}"/><stop offset="1" stop-color="#A9823E"/></linearGradient>'
             '</defs>')
    # table
    p.append(f'<rect width="{W}" height="{H}" fill="url(#linenG)"/><rect width="{W}" height="{H}" filter="url(#linen)" opacity=".7"/>')
    # soft vignette of warm light at the top (from the lights)
    p.append(f'<ellipse class="warm" cx="160" cy="30" rx="190" ry="70" fill="#FFE2B0" fill-opacity=".28" filter="url(#glow)"/>')
    # drifting bokeh (behind everything)
    for i in range(9):
        cx, cy, r = R.uniform(10, 310), R.uniform(8, 130), R.uniform(7, 14)
        p.append(f'<g class="bok" style="--dx:{f(R.uniform(-9,9))}px;--dy:{f(R.uniform(-7,7))}px;animation-delay:{f(-R.uniform(0,12))}s;animation-duration:{f(R.uniform(9,15))}s"><circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="#FFE4AE" fill-opacity="{f(R.uniform(.26,.42))}" filter="url(#bokeh)"/></g>')
    # eucalyptus: top-left and bottom-right
    p.append(leaf_sprig([(-8, 10), (34, 20), (52, 48), (78, 72)], 7, 0.3, cls="sprig s1"))
    p.append(leaf_sprig([(330, 228), (286, 230), (262, 200), (236, 176)], 7, 0.45, cls="sprig s2"))
    # string lights: cord + bulbs
    cord = "M-10 26 C50 52 110 8 170 34 S260 56 330 18"
    p.append(f'<path class="cord" pathLength="100" d="{cord}" fill="none" stroke="{NAVY}" stroke-width="1.1" stroke-linecap="round" stroke-opacity=".8"/>')
    # sample bulb positions along the cord (approximate by evaluating the two cubic segments)
    def cub(P, t):
        (x0,y0),(x1,y1),(x2,y2),(x3,y3) = P; mt=1-t
        return (mt**3*x0+3*mt*mt*t*x1+3*mt*t*t*x2+t**3*x3, mt**3*y0+3*mt*mt*t*y1+3*mt*t*t*y2+t**3*y3)
    seg1 = [(-10,26),(50,52),(110,8),(170,34)]
    seg2 = [(170,34),(230,60),(260,56),(330,18)]   # S = reflected control (230,60)
    bulbs = [cub(seg1,.18), cub(seg1,.42), cub(seg1,.68), cub(seg1,.92), cub(seg2,.3), cub(seg2,.6), cub(seg2,.85)]
    for i,(bx,by) in enumerate(bulbs):
        d = 1.3 + i*0.18
        p.append(f'<g class="bulb" style="animation-delay:{f(d)}s">'
                 f'<circle class="halo" cx="{f(bx)}" cy="{f(by+9)}" r="13" fill="#FFE2A8" fill-opacity=".55" filter="url(#glow)" style="animation-delay:{f(d+0.8+R.uniform(0,1.4))}s;animation-duration:{f(R.uniform(2.8,4.6))}s"/>'
                 f'<path d="M{f(bx-1.6)} {f(by)} v3.2 h3.2 v-3.2 z" fill="{NAVY}"/>'
                 f'<path d="M{f(bx)} {f(by+3)} C{f(bx-5)} {f(by+6)} {f(bx-5.5)} {f(by+14)} {f(bx)} {f(by+16)} C{f(bx+5.5)} {f(by+14)} {f(bx+5)} {f(by+6)} {f(bx)} {f(by+3)} Z" fill="url(#bulb)"/>'
                 f'<ellipse cx="{f(bx-1.4)}" cy="{f(by+8)}" rx="1.1" ry="2.2" fill="#FFFFFF" fill-opacity=".55"/>'
                 '</g>')
    # handcrafted card (folded, ivory) with quilled spirals — top centre-right
    p.append('<g class="deco" style="animation-delay:1.8s"><g transform="translate(212 92) rotate(8)">'
             f'<rect x="-21" y="-14" width="48" height="34" rx="1.5" fill="{SHADOW}" fill-opacity=".22" filter="url(#soft2)"/>'
             f'<rect x="-24" y="-17" width="48" height="34" rx="1.5" fill="{IVORY}"/><rect x="-24" y="-17" width="48" height="34" rx="1.5" fill="none" stroke="{IVORY_D}" stroke-width=".7"/>'
             f'<path d="M-24 -17 V17" stroke="{IVORY_D}" stroke-width=".9"/>'
             f'<path class="quill q1" pathLength="100" d="{spiral(-8, -2, 2.4, .5, .95)}" fill="none" stroke="{PERI_D}" stroke-width="1.1" stroke-linecap="round"/>'
             f'<path class="quill q2" pathLength="100" d="{spiral(6, 4, 2.2, .5, .8)}" fill="none" stroke="#E0A7B4" stroke-width="1.1" stroke-linecap="round"/>'
             f'<path class="quill q3" pathLength="100" d="{spiral(13, -7, 1.9, .4, .7)}" fill="none" stroke="{GOLD_D}" stroke-width="1" stroke-linecap="round"/>'
             f'<path class="quill q4" pathLength="100" d="M-14 10 C-8 4 0 12 8 6" fill="none" stroke="#8FA08A" stroke-width="1" stroke-linecap="round"/>'
             '</g></g>')
    # ribbon spool at the right edge + unspooling ribbon that becomes the box's horizontal band
    p.append('<g class="deco" style="animation-delay:1.5s"><g transform="translate(284 150)">'
             f'<circle cx="2" cy="3" r="17" fill="{SHADOW}" fill-opacity=".22" filter="url(#soft2)"/>'
             f'<circle cx="0" cy="0" r="17" fill="{IVORY}"/><circle cx="0" cy="0" r="17" fill="none" stroke="{IVORY_D}" stroke-width=".8"/>'
             f'<circle cx="0" cy="0" r="12.5" fill="{PERI}"/><circle cx="0" cy="0" r="12.5" fill="none" stroke="{PERI_D}" stroke-width=".6" stroke-opacity=".7"/>'
             f'<circle cx="0" cy="0" r="9.5" fill="none" stroke="#FFFFFF" stroke-opacity=".25" stroke-width=".7"/><circle cx="0" cy="0" r="6.5" fill="none" stroke="#FFFFFF" stroke-opacity=".2" stroke-width=".7"/>'
             f'<circle cx="0" cy="0" r="3.2" fill="{IVORY}"/>'
             '</g></g>')
    # main gift box (navy paper, periwinkle ribbon). Bands drawn by the unspooling ribbon.
    BX, BY, BW, BH, BR = 124, 142, 88, 68, -8
    p.append(gift_box(BX, BY, BW, BH, BR, NAVY, NAVY2, PERI, "deco box1", 1.4, ribbon_cls="rib", rib_w=7.5))
    # ribbon path: from spool (284,150) curving to the box's right band end. (drawn before box bands finish; sits under bow)
    p.append(f'<path class="unspool" pathLength="100" d="M272 150 C240 150 232 128 206 138 C190 144 184 146 169 148" fill="none" stroke="{PERI}" stroke-width="7.5" stroke-linecap="round"/>')
    p.append(f'<path class="unspool" pathLength="100" d="M272 147 C240 147 232 125 206 135 C190 141 184 143 169 145" fill="none" stroke="#FFFFFF" stroke-opacity=".28" stroke-width=".7" stroke-linecap="round"/>')
    p.append(bow(BX, BY, BR, PERI, PERI_D, 1.0, "bow", 4.2))
    # small ivory box with navy ribbon, top right under the lights
    p.append(gift_box(262, 96, 46, 38, 16, IVORY, IVORY_D, NAVY, "deco box2", 1.6, ribbon_cls="rib2", rib_w=5))
    p.append(bow(262, 96, 16, NAVY2, NAVY, 0.62, "bow b2", 4.7))
    # scrub jar (open, from above) bottom-left + lid + herbs sprinkling in
    JX, JY = 60, 184
    p.append('<g class="deco" style="animation-delay:1.7s">'
             f'<circle cx="{JX+2}" cy="{JY+4}" r="25" fill="{SHADOW}" fill-opacity=".25" filter="url(#soft)"/>'
             f'<circle cx="{JX}" cy="{JY}" r="25" fill="{IVORY}"/><circle cx="{JX}" cy="{JY}" r="25" fill="url(#rim)"/>'
             f'<circle cx="{JX}" cy="{JY}" r="20" fill="url(#scrub)"/><circle cx="{JX}" cy="{JY}" r="20" fill="none" stroke="#C9BBAA" stroke-width=".6"/>'
             f'<circle cx="{JX}" cy="{JY}" r="25" fill="none" stroke="#D9CCBD" stroke-width="1"/>'
             '</g>')
    # lid beside the jar (gold ring, ivory top, "ritual scrub" label ring)
    p.append('<g class="deco" style="animation-delay:1.9s"><g transform="translate(22 214)">'
             f'<circle cx="1.5" cy="2.5" r="15" fill="{SHADOW}" fill-opacity=".22" filter="url(#soft2)"/>'
             f'<circle cx="0" cy="0" r="15" fill="url(#goldG)"/><circle cx="0" cy="0" r="12.4" fill="{IVORY}"/>'
             f'<circle cx="0" cy="0" r="8.6" fill="none" stroke="{PERI_D}" stroke-width=".7" stroke-opacity=".8"/>'
             f'<path d="M-4 -1.2 Q0 -4 4 -1.2 M-3 2 Q0 4 3 2" fill="none" stroke="{PERI_D}" stroke-width=".7" stroke-linecap="round" stroke-opacity=".8"/>'
             '</g></g>')
    # scrub texture + herbs that fall in
    for i in range(26):
        a = R.uniform(0, 2*math.pi); rr = R.uniform(0, 16.5)
        hx, hy = JX + rr*math.cos(a), JY + rr*math.sin(a)
        kind = R.random()
        if kind < .45: col, rx, ry = "#8FA08A", R.uniform(1.6, 3), R.uniform(.7, 1.2)      # sage/rosemary
        elif kind < .75: col, rx, ry = "#9A8FC9", R.uniform(1.2, 2), R.uniform(.9, 1.4)   # lavender
        else: col, rx, ry = "#E7B6C0", R.uniform(1.4, 2.4), R.uniform(1, 1.6)              # petals
        p.append(f'<g class="herb" style="animation-delay:{f(2.1 + i*0.045)}s"><ellipse cx="{f(hx)}" cy="{f(hy)}" rx="{f(rx)}" ry="{f(ry)}" transform="rotate({f(R.uniform(0,180))} {f(hx)} {f(hy)})" fill="{col}" fill-opacity="{f(R.uniform(.7,.95))}"/></g>')
    # a rosemary sprig resting by the jar
    p.append('<g class="deco" style="animation-delay:2s"><g transform="translate(92 210) rotate(-28)">'
             f'<path d="M0 0 H34" stroke="#6F7F62" stroke-width="1" stroke-linecap="round"/>'
             + "".join(f'<path d="M{f(4+i*3.2)} 0 l{f(R.uniform(2.5,4))} {f(-R.uniform(3,5))} M{f(5.5+i*3.2)} 0 l{f(R.uniform(2.5,4))} {f(R.uniform(3,5))}" stroke="#7F9272" stroke-width=".9" stroke-linecap="round" fill="none"/>' for i in range(9))
             + '</g></g>')
    # gift tag hanging from the bow by a string, resting bottom-centre; a line writes itself
    p.append(f'<path class="string" pathLength="100" d="M{BX+2} {BY+8} C{BX+8} {BY+24} 150 190 160 198" fill="none" stroke="{PERI_D}" stroke-width=".9" stroke-linecap="round"/>')
    p.append('<g class="tag"><g transform="translate(160 198) rotate(14)">'
             f'<path d="M2 2 L10 -10 H46 Q49 -10 49 -7 V17 Q49 20 46 20 H10 Z" fill="{SHADOW}" fill-opacity=".22" filter="url(#soft2)"/>'
             f'<path d="M0 0 L8 -12 H44 Q47 -12 47 -9 V15 Q47 18 44 18 H8 Z" fill="{IVORY}"/>'
             f'<path d="M0 0 L8 -12 H44 Q47 -12 47 -9 V15 Q47 18 44 18 H8 Z" fill="none" stroke="{IVORY_D}" stroke-width=".8"/>'
             f'<circle cx="7" cy="3" r="1.7" fill="none" stroke="{PERI_D}" stroke-width=".8"/>'
             f'<path class="script" pathLength="100" d="M13 6 c2 -7 5 -8 5 -3 s-3 8 0 5 s3 -7 5 -3 s-2 9 2 5 c3 -3 4 -6 5 -2 c1 3 2 3 5 -1 c2 -3 3 -2 4 1 l2 2" fill="none" stroke="{NAVY}" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/>'
             '</g></g>')
    # fountain pen beside the tag
    p.append('<g class="deco pen" style="animation-delay:2.2s"><g transform="translate(236 206) rotate(-34)">'
             f'<rect x="-30" y="-2.6" width="52" height="5.6" rx="2.6" fill="{SHADOW}" fill-opacity=".22" filter="url(#soft2)" transform="translate(2 3)"/>'
             f'<rect x="-30" y="-2.8" width="46" height="5.6" rx="2.8" fill="{NAVY}"/>'
             f'<rect x="-30" y="-2.8" width="46" height="2.2" rx="1.1" fill="#FFFFFF" fill-opacity=".14"/>'
             f'<rect x="-14" y="-2.8" width="2.2" height="5.6" fill="url(#goldG)"/>'
             f'<path d="M16 -2.2 L26 0 L16 2.2 Z" fill="url(#goldG)"/><path d="M18 0 H25" stroke="#7A5A22" stroke-width=".4"/>'
             '</g></g>')

    # festive drink: a coupe seen from above, bubbles rising; and a plate of light bites
    CX, CY = 158, 80
    p.append('<g class="deco" style="animation-delay:1.95s">'
             f'<circle cx="{CX+1.5}" cy="{CY+3}" r="14" fill="{SHADOW}" fill-opacity=".22" filter="url(#soft2)"/>'
             f'<circle cx="{CX}" cy="{CY}" r="14" fill="#FBF7F1" fill-opacity=".9"/>'
             f'<circle cx="{CX}" cy="{CY}" r="11.5" fill="url(#fizz)"/>'
             f'<circle cx="{CX}" cy="{CY}" r="14" fill="none" stroke="url(#goldG)" stroke-width="1.1"/>'
             f'<circle cx="{CX}" cy="{CY}" r="11.5" fill="none" stroke="#E6C27A" stroke-width=".5" stroke-opacity=".7"/>'
             f'<path d="M{CX-9} {CY-7} Q{CX-4} {CY-12} {CX+2} {CY-10}" fill="none" stroke="#FFFFFF" stroke-opacity=".7" stroke-width="1.2" stroke-linecap="round"/>'
             '</g>')
    for i in range(14):
        a = R.uniform(0, 2*math.pi); rr = R.uniform(0, 9.5)
        bx, by = CX + rr*math.cos(a), CY + rr*math.sin(a)
        p.append(f'<g class="bub" style="animation-delay:{f(-R.uniform(0,3))}s;animation-duration:{f(R.uniform(1.8,3.2))}s"><circle cx="{f(bx)}" cy="{f(by)}" r="{f(R.uniform(.5,1.2))}" fill="#FFFFFF" fill-opacity=".85"/></g>')
    PX, PY = 108, 86
    p.append('<g class="deco" style="animation-delay:2.05s">'
             f'<circle cx="{PX+1.5}" cy="{PY+3}" r="19" fill="{SHADOW}" fill-opacity=".22" filter="url(#soft2)"/>'
             f'<circle cx="{PX}" cy="{PY}" r="19" fill="{IVORY}"/><circle cx="{PX}" cy="{PY}" r="19" fill="none" stroke="{IVORY_D}" stroke-width=".8"/>'
             f'<circle cx="{PX}" cy="{PY}" r="15.5" fill="none" stroke="{PERI_D}" stroke-width=".6" stroke-opacity=".6"/>'
             # macaron (blush), a sablé with a dot of jam, a chocolate truffle, a rosemary sprig
             f'<circle cx="{PX-6}" cy="{PY-4}" r="5" fill="#E9B4BE"/><path d="M{PX-11} {PY-4} H{PX-1}" stroke="#F6D9DF" stroke-width="1.6"/><circle cx="{PX-6}" cy="{PY-4}" r="5" fill="none" stroke="#D99AA7" stroke-width=".5"/>'
             f'<circle cx="{PX+6}" cy="{PY-2}" r="5.2" fill="#F1DDB8"/><circle cx="{PX+6}" cy="{PY-2}" r="5.2" fill="none" stroke="#D9BE8E" stroke-width=".5"/><circle cx="{PX+6}" cy="{PY-2}" r="1.8" fill="#C94C5A"/>'
             f'<circle cx="{PX-1}" cy="{PY+7}" r="4.4" fill="#4A2E24"/><circle cx="{PX-2.2}" cy="{PY+5.6}" r="1.3" fill="#FFFFFF" fill-opacity=".25"/>'
             f'<path d="M{PX+5} {PY+10} l6 -5 M{PX+7} {PY+8.5} l1.5 -2.5 M{PX+9} {PY+6.8} l1.5 -2.5 M{PX+7.5} {PY+9} l2.5 1 M{PX+9.5} {PY+7.4} l2.5 1" stroke="#7F9272" stroke-width=".9" stroke-linecap="round" fill="none"/>'
             '</g>')
    # sparkle burst when the bow blooms
    for i in range(12):
        a = i * math.pi * 2 / 12 + R.uniform(-.2, .2); d = R.uniform(26, 40)
        p.append(f'<g class="burst" style="--bx:{f(d*math.cos(a))}px;--by:{f(d*math.sin(a))}px;animation-delay:{f(4.25+R.uniform(0,.15))}s, 6s"><circle cx="{BX}" cy="{BY}" r="{f(R.uniform(1,1.9))}" fill="{GOLD}"/></g>')
    # sparkles
    for i, (sx, sy, ss) in enumerate([(100, 60, 3.2), (196, 60, 2.4), (300, 120, 2.8), (40, 150, 2.2), (214, 170, 2.6), (120, 212, 2.3), (186, 112, 2.1), (276, 212, 2.4), (62, 112, 2.6), (240, 50, 2.2), (150, 226, 2.4), (18, 70, 2.3), (305, 180, 2.5)]):
        p.append(sparkle(sx, sy, ss, "spk", 5.2 + i*0.37, R.uniform(2.6, 4.2)))
    p.append('</svg>')
    return "".join(p)

HERO = build_hero()

def drift_layer():
    """Leaves, petals and glitter falling across the page background (behind the card)."""
    out = ['<div class="drift" aria-hidden="true">']
    for i in range(28):
        x = R.uniform(1, 97); w = R.uniform(14, 28); h = w * R.uniform(.55, .68)
        col = R.choice(["#A9B4EC", "#C3CBE8", "#B9C2EE", "#E9B4BE", "#F3D59C"])
        dur = R.uniform(14, 28); delay = -R.uniform(0, 28)
        out.append(f'<svg class="lf" width="{f(w)}" height="{f(w)}" viewBox="-16 -16 32 32" style="left:{f(x)}%;--sx:{f(R.uniform(-60,60))}px;--rot:{f(R.uniform(160,540))}deg;animation-duration:{f(dur)}s;animation-delay:{f(delay)}s">'
                   f'<ellipse cx="0" cy="0" rx="{f(w/2)}" ry="{f(h/2)}" fill="{col}" fill-opacity=".8"/>'
                   f'<path d="M{f(-w/2+2)} 0 H{f(w/2-2)}" stroke="{STEM}" stroke-width=".8" stroke-opacity=".6"/></svg>')
    for i in range(14):
        x = R.uniform(1, 98); y = R.uniform(1, 98); sz = R.uniform(5, 10)
        out.append(f'<svg class="gl" width="{f(sz)}" height="{f(sz)}" viewBox="-5 -5 10 10" style="left:{f(x)}%;top:{f(y)}%;animation-duration:{f(R.uniform(2.4,4.6))}s;animation-delay:{f(-R.uniform(0,5))}s">'
                   f'<path d="M0 -5 Q0 0 5 0 Q0 0 0 5 Q0 0 -5 0 Q0 0 0 -5 Z" fill="{GOLD}"/></svg>')
    out.append('</div>')
    return "".join(out)

def corner_sprig():
    R.seed(77)
    return (f'<svg class="corner tl" viewBox="0 0 118 118" aria-hidden="true">{leaf_sprig([(-4, -2), (30, 18), (44, 46), (62, 70)], 5, 1.2, cls="sprig")}</svg>'
            f'<svg class="corner tr" viewBox="0 0 118 118" aria-hidden="true">{leaf_sprig([(-4, -2), (28, 20), (46, 44), (60, 72)], 5, 1.35, cls="sprig")}</svg>'
            f'<svg class="corner bl" viewBox="0 0 118 118" aria-hidden="true">{leaf_sprig([(-4, -2), (32, 16), (42, 48), (64, 68)], 5, 1.5, cls="sprig")}</svg>'
            f'<svg class="corner br" viewBox="0 0 118 118" aria-hidden="true">{leaf_sprig([(-4, -2), (26, 22), (48, 42), (58, 74)], 5, 1.65, cls="sprig")}</svg>')

def glitter():
    out = ['<div class="glit" aria-hidden="true">']
    for i in range(16):
        x = R.choice([R.uniform(1, 9), R.uniform(91, 99)]); y = R.uniform(2, 98)
        out.append(f'<i style="left:{f(x)}%;top:{f(y)}%;animation-duration:{f(R.uniform(2.2,4.4))}s;animation-delay:{f(-R.uniform(0,4))}s;width:{f(R.uniform(3,6))}px;height:{f(R.uniform(3,6))}px"></i>')
    out.append('</div>')
    return "".join(out)

DRIFT = drift_layer()
CORNERS = corner_sprig()
GLITTER = glitter()

STRIP = f'''<svg class="strip" viewBox="0 0 220 54" aria-hidden="true" fill="none" stroke="{PERI_D}" stroke-width="1.05" stroke-linecap="round" stroke-linejoin="round">
  <g class="draw">
    <!-- scrub jar -->
    <path pathLength="100" d="M22 18 H54 M24 18 V44 Q24 48 28 48 H48 Q52 48 52 44 V18"/>
    <path pathLength="100" d="M20 14 H56 Q58 14 58 16 V18 H18 V16 Q18 14 20 14 Z"/>
    <path pathLength="100" d="M30 28 H46 M30 34 H42"/>
    <path pathLength="100" d="M34 10 C36 6 40 6 42 10 M38 6 V2"/>
    <!-- handcrafted card with a quilled curl -->
    <path pathLength="100" d="M86 12 H134 V46 H86 Z M86 12 L110 30 L134 12"/>
    <path pathLength="100" d="{spiral(110, 38, 1.6, .5, .9)}"/>
    <!-- wrapped gift -->
    <path pathLength="100" d="M158 22 H206 V48 H158 Z M158 22 H206 M182 22 V48 M158 35 H206"/>
    <path pathLength="100" d="M182 22 C174 10 164 12 170 18 C174 22 180 22 182 22 C190 10 200 12 194 18 C190 22 184 22 182 22"/>
  </g>
</svg>'''

PANEL_ICON = f'''<svg class="gifticon" viewBox="0 0 90 70" aria-hidden="true" fill="none" stroke="{PERI_D}" stroke-width="1.05" stroke-linecap="round" stroke-linejoin="round">
  <g class="draw">
    <path pathLength="100" d="M22 30 H68 V60 H22 Z M22 30 H68 M45 30 V60 M22 44 H68"/>
    <path pathLength="100" d="M45 30 C36 14 24 18 32 26 C36 30 42 30 45 30 C54 14 66 18 58 26 C54 30 48 30 45 30"/>
    <path pathLength="100" d="M14 20 l2 -4 l2 4 l-2 4 Z M74 14 l1.5 -3 l1.5 3 l-1.5 3 Z"/>
  </g>
</svg>'''

def esc(s): return s

page = f'''<!doctype html>
<!--
  Wand & Willow Events · Totally Gifted — make & take holiday gifting invitation (Invite as Art, Dec 2, 2026).
  Built by _templates/build_wand_willow.py. Edit the EVENT block at the bottom (or in the script and re-run).
  Booking: EVENT.bookUrl -> the button goes to the registration page on wandandwillowevents.com.
-->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#161D4F">
<meta name="description" content="{html.escape(EVENT['ogDescription'])} · Invitation by Invite as Art">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{html.escape(EVENT['siteName'])}">
<meta property="og:title" content="Totally Gifted · A make &amp; take holiday gifting evening · Wand &amp; Willow Events">
<meta property="og:description" content="{html.escape(EVENT['ogDescription'])}">
<meta property="og:image" content="https://1294962213sh.github.io/wand-willow-gifted/preview.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../demo/icon.svg" type="image/svg+xml">
<title>Totally Gifted · Wand &amp; Willow Events</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Jost:wght@400;500&display=swap">
<style>
  :root {{
    --ground: #161D4F;          /* page: Wand & Willow navy, evening */
    --ground-deep: #0E1236;
    --card: #F6E9E7;            /* invitation card: blush paper (from the reel) */
    --card-deep: #EFDCDA;
    --peri: #5C6CD6;            /* periwinkle: frame, rules, small caps */
    --peri-dim: rgba(92,108,214,.42);
    --ink: {NAVY};              /* navy: display text, button */
    --ink-soft: #5E5A86;
    --gold: #D9B26A;            /* warm light: sheen, sparkles */
    --paper: #FBF6F2;           /* booking panel: ivory */
    --paper-line: rgba(92,108,214,.45);
    --display: "Cormorant Garamond", "Garamond", "Georgia", serif;
    --body: "Jost", "Futura", "Helvetica Neue", Arial, sans-serif;
    color-scheme: light;
  }}
  * {{ box-sizing: border-box; }}
  [hidden] {{ display: none !important; }}
  html {{ background: var(--ground); }}
  body {{
    margin: 0; background: radial-gradient(120% 80% at 50% 0%, #222C6E 0%, var(--ground) 45%, var(--ground-deep) 100%) fixed; color: var(--ink);
    font-family: var(--body); font-size: 16px; line-height: 1.5; min-height: 100vh; position: relative; overflow-x: hidden;
    padding-block: max(18px, env(safe-area-inset-top, 0px)) max(36px, env(safe-area-inset-bottom, 0px));
    padding-left: max(22px, env(safe-area-inset-left, 0px));
    padding-right: max(22px, env(safe-area-inset-right, 0px));
    -webkit-font-smoothing: antialiased;
  }}
  /* soft bokeh orbs floating behind the card, like the lights in the reel */
  .orbs {{ position: fixed; inset: 0; pointer-events: none; z-index: 0; overflow: hidden; }}
  .orb {{ position: absolute; border-radius: 50%; background: radial-gradient(circle at 40% 35%, rgba(255,232,180,.55), rgba(255,220,160,.12) 60%, transparent 72%); filter: blur(6px); opacity: .55; }}
  .wrap {{ max-width: 430px; margin: 0 auto; display: grid; gap: 16px; position: relative; z-index: 1; }}

  /* ---------- Invitation card ---------- */
  .invite {{
    position: relative; border-radius: 6px; overflow: hidden;
    background: radial-gradient(120% 90% at 50% 0%, var(--card) 0%, var(--card-deep) 100%);
    box-shadow: 0 24px 60px rgba(0,0,0,.5), 0 0 0 1px rgba(255,255,255,.06);
    padding: 10px;
  }}
  .invite::after {{ content: ""; position: absolute; inset: 0; pointer-events: none; border-radius: inherit; background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='g'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .3  0 0 0 0 .25  0 0 0 0 .4  0 0 0 1 0'/></filter><rect width='220' height='220' filter='url(%23g)'/></svg>"); opacity: .05; mix-blend-mode: multiply; z-index: 0; }}
  .invite > * {{ position: relative; z-index: 1; }}
  .frame {{
    position: relative; text-align: center;
    border: 1px solid var(--peri); outline: 1px solid var(--peri-dim); outline-offset: 3px;
    padding: 14px 10px 30px; min-width: 0;
  }}
  .frame::after {{ content: ""; position: absolute; inset: -1px; pointer-events: none; background: linear-gradient(115deg, transparent 42%, rgba(255,235,200,.35) 50%, transparent 58%); background-size: 260% 100%; }}
  .cnr {{ position: absolute; width: 14px; height: 14px; border: 1px solid var(--peri); pointer-events: none; }}
  .cnr.tl {{ top: 4px; left: 4px; border-right: 0; border-bottom: 0; }}
  .cnr.tr {{ top: 4px; right: 4px; border-left: 0; border-bottom: 0; }}
  .cnr.bl {{ bottom: 4px; left: 4px; border-right: 0; border-top: 0; }}
  .cnr.br {{ bottom: 4px; right: 4px; border-left: 0; border-top: 0; }}
  /* the gifting table */
  .herowrap {{ position: relative; margin: 0 auto 20px; width: 100%; max-width: 360px; aspect-ratio: 320 / 236; border-radius: 3px; overflow: hidden; box-shadow: 0 10px 30px rgba(31,42,107,.28), 0 0 0 1px rgba(92,108,214,.35); }}
  .hero {{ position: absolute; inset: 0; width: 100%; height: 100%; display: block; }}
  .herowrap::after {{ content: ""; position: absolute; inset: 0; pointer-events: none; background: linear-gradient(115deg, transparent 40%, rgba(255,245,220,.3) 50%, transparent 60%); background-size: 260% 100%; }}
  .herowrap::before {{ content: ""; position: absolute; inset: 0; pointer-events: none; z-index: 1; box-shadow: inset 0 0 40px rgba(92,80,120,.22); }}
  .eyebrow {{ margin: 0 0 6px; font-size: 11px; letter-spacing: .26em; text-transform: uppercase; color: var(--peri); font-weight: 500; }}
  .sub {{ margin: 0 0 12px; font-family: var(--display); font-style: italic; font-size: 19px; color: var(--ink-soft); text-wrap: balance; }}
  h1 {{
    margin: 0; font-family: var(--display); font-weight: 500; font-style: italic;
    font-size: clamp(40px, 11.5vw, 52px); line-height: 1.02; letter-spacing: .005em;
    color: var(--ink); text-wrap: balance;
  }}
  h1 span {{ display: block; font-style: normal; font-weight: 400; font-size: .27em; letter-spacing: .16em; text-transform: uppercase; margin-top: 12px; color: var(--ink-soft); text-wrap: balance; }}
  .orn {{ display: flex; align-items: center; justify-content: center; gap: 10px; margin: 18px auto 16px; color: var(--peri); }}
  .orn::before, .orn::after {{ content: ""; width: 56px; height: 1px; background: var(--peri); opacity: .8; }}
  .orn svg {{ width: 16px; height: 12px; }}
  .when {{ margin: 0; font-family: var(--display); font-size: clamp(16px, 4.7vw, 21px); font-weight: 600; color: var(--ink); line-height: 1.3; white-space: nowrap; }}
  .where {{ margin: 2px 0 0; font-family: var(--display); font-size: 18px; color: var(--ink-soft); }}
  .strip {{ display: block; width: 190px; height: 48px; margin: 18px auto 0; }}
  .note {{ margin: 16px auto 0; max-width: none; padding: 0 2px; font-family: var(--display); font-style: italic; font-size: 17px; line-height: 1.45; color: var(--ink-soft); text-wrap: pretty; }}
  .actions {{ margin-top: 22px; display: grid; gap: 8px; }}
  .actions .lbl {{ font-size: 10px; letter-spacing: .22em; text-transform: uppercase; color: var(--peri); opacity: .9; }}
  .row2 {{ display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 8px; min-width: 0; }}
  #map {{ justify-self: center; padding-inline: 22px; }}
  .pill {{
    display: inline-flex; align-items: center; justify-content: center; gap: 6px; min-width: 0;
    font-size: 10.5px; letter-spacing: .08em; text-transform: uppercase; font-weight: 500; white-space: nowrap; overflow: hidden;
    color: var(--ink); text-decoration: none; cursor: pointer;
    border: 1px solid var(--peri-dim); border-radius: 999px; padding: 10px 6px; background: rgba(255,255,255,.35);
  }}
  .pill:hover {{ border-color: var(--peri); background: rgba(92,108,214,.1); }}
  .pill svg {{ width: 13px; height: 13px; flex: none; }}
  .pill:focus-visible, .btn:focus-visible {{ outline: 2px solid var(--peri); outline-offset: 2px; }}
  /* ---------- Booking panel ---------- */
  .rsvp {{
    background: var(--paper); color: var(--ink); border-radius: 6px;
    padding: 24px 14px 22px; box-shadow: 0 14px 36px rgba(0,0,0,.4);
    position: relative; overflow: hidden; text-align: center;
  }}
  .rsvp::before {{ content: ""; position: absolute; inset: 7px; border: 1px solid var(--paper-line); border-radius: 3px; pointer-events: none; z-index: 1; }}
  .rsvp::after {{ content: ""; position: absolute; inset: 0; pointer-events: none; opacity: .6; background: radial-gradient(60% 50% at 100% 0%, rgba(255,228,180,.45), transparent 70%), radial-gradient(50% 40% at 0% 100%, rgba(169,180,236,.35), transparent 70%); }}
  .rsvp > * {{ position: relative; z-index: 2; }}
  .rsvp h2 {{ font-family: var(--display); font-weight: 500; font-size: clamp(23px, 7vw, 28px); margin: 0 0 8px; padding: 0 44px; color: var(--ink); line-height: 1.1; }}
  .gifticon {{ position: absolute; right: 8px; top: 2px; width: 54px; height: 42px; opacity: .9; z-index: 1; pointer-events: none; }}
  .price {{ margin: 0 0 14px; font-family: var(--display); font-size: 20px; color: var(--ink-soft); }}
  .price b {{ font-size: 30px; font-weight: 500; color: var(--ink); }}
  .incl {{ list-style: none; padding: 0; margin: 10px auto 18px; width: fit-content; max-width: 100%; display: grid; gap: 7px; text-align: left; font-size: 14.5px; color: var(--ink); text-wrap: pretty; }}
  .incl li {{ display: grid; grid-template-columns: 14px 1fr; gap: 8px; }}
  .incl li::before {{ content: "\\2726"; color: var(--peri); font-size: 10px; margin-top: 4px; }}
  .btn {{
    display: block; width: 100%; font: 500 14px var(--body); letter-spacing: .14em; text-transform: uppercase;
    padding: 15px; border-radius: 4px; border: 0; cursor: pointer; text-decoration: none; text-align: center;
    background: var(--ink); color: #FBF6F2; margin-top: 2px; box-shadow: inset 0 0 0 1px rgba(169,180,236,.55); position: relative; overflow: hidden;
  }}
  .btn::after {{ content: ""; position: absolute; inset: 0; background: linear-gradient(115deg, transparent 40%, rgba(255,240,210,.28) 50%, transparent 60%); background-size: 260% 100%; }}
  .btn:hover {{ background: #2B378A; }}
  .hint {{ font-size: 12px; color: var(--ink-soft); margin: 12px 0 0; text-align: center; }}
  .foot {{ text-align: center; font-size: 10px; color: rgba(251,246,242,.55); letter-spacing: .2em; text-transform: uppercase; margin: 0; }}
  .credit {{ margin: -10px 0 0; text-align: center; font-size: 10px; letter-spacing: .2em; text-transform: uppercase; color: rgba(251,246,242,.6); }}
  .credit a {{ color: inherit; opacity: .8; text-decoration: none; border-bottom: 1px solid currentColor; padding-bottom: 1px; }}
  .credit a:hover {{ opacity: 1; }}

  /* drifting eucalyptus + petals across the whole page, behind the card */
  .drift {{ position: fixed; inset: 0; pointer-events: none; z-index: 0; overflow: hidden; }}
  .drift .lf {{ position: absolute; top: -40px; opacity: 0; }}
  .drift .gl {{ position: absolute; opacity: .7; }}
  /* eucalyptus at the four corners of the card frame */
  .corner {{ position: absolute; width: 118px; height: 118px; pointer-events: none; z-index: 2; overflow: visible; }}
  .corner.tl {{ left: -6px; top: -6px; }}
  .corner.tr {{ right: -6px; top: -6px; transform: scaleX(-1); }}
  .corner.bl {{ left: -6px; bottom: -6px; transform: scaleY(-1); }}
  .corner.br {{ right: -6px; bottom: -6px; transform: scale(-1,-1); }}
  .corner .sprig {{ transform-box: fill-box; transform-origin: 0% 0%; }}
  .corner .leaf {{ opacity: 1; }}
  .glit {{ position: absolute; inset: 0; pointer-events: none; z-index: 2; overflow: hidden; }}
  .glit i {{ position: absolute; width: 5px; height: 5px; background: radial-gradient(circle, #FFF2CC 0%, #F3D59C 45%, transparent 70%); border-radius: 50%; opacity: .5; }}
  /* ---------- Rest states (animation off): everything finished ---------- */
  .hero .sprig {{ transform-box: fill-box; }}
  .hero .s1 {{ transform-origin: 0% 0%; }} .hero .s2 {{ transform-origin: 100% 100%; }}
  .hero .halo {{ transform-box: fill-box; transform-origin: center; }}
  .hero .deco, .hero .bow {{ transform-box: fill-box; transform-origin: center; }}
  .hero .bok {{ transform-box: fill-box; transform-origin: center; }}
  .hero .tag {{ transform-box: fill-box; transform-origin: 20% 0%; }}
  .hero .spk {{ transform-box: fill-box; transform-origin: center; opacity: .9; }}
  .hero .bub {{ transform-box: fill-box; transform-origin: center; opacity: .6; }}
  .hero .burst {{ transform-box: fill-box; transform-origin: center; opacity: 0; }}
  .hero .cord, .hero .rib, .hero .rib2, .hero .unspool, .hero .script, .hero .quill, .hero .string {{ stroke-dasharray: 100 120; stroke-dashoffset: 0; }}
  .strip .draw path, .gifticon .draw path {{ stroke-dasharray: 100 120; stroke-dashoffset: 0; }}
  /* ---------- Motion ---------- */
  @media (prefers-reduced-motion: no-preference) {{
    .orb {{ animation: orb var(--t, 16s) ease-in-out var(--d, 0s) infinite alternate; }}
    .drift .lf {{ opacity: 0; animation: fall linear infinite; }}
    .drift .gl {{ animation: twinkle2 ease-in-out infinite; }}
    .corner .sprig {{ animation: swayz 6s ease-in-out 2s infinite; }}
    .corner .leaf {{ opacity: 0; animation: appear .9s ease-out both; }}
    .glit i {{ animation: twinkle2 ease-in-out infinite; }}
    .hero .bub {{ animation: bubble ease-in infinite; }}
    .hero .burst {{ opacity: 0; animation: burst .9s cubic-bezier(.2,.7,.3,1) both, loopBurst 12s linear 6s infinite; }}

    .herowrap {{ animation: lift .9s ease-out both; }}
    .hero .leaf {{ opacity: 0; animation: appear .9s ease-out both; }}
    .hero .sprig {{ animation: swayz 7s ease-in-out 3s infinite; }}
    .hero .cord {{ stroke-dashoffset: 101; animation: drawin 1.3s ease-in-out .6s both; }}
    .hero .bulb {{ opacity: 0; animation: lightup .5s ease-out both; }}
    .hero .halo {{ animation: twinkle ease-in-out infinite; }}
    .hero .warm {{ opacity: 0; animation: appear 2s ease-out 1.6s both; }}
    .hero .bok {{ animation: bokdrift ease-in-out infinite alternate; }}
    .hero .deco {{ opacity: 0; animation: settle 1s cubic-bezier(.2,.8,.3,1) both; }}
    .hero .herb {{ opacity: 0; animation: sprinkle .7s cubic-bezier(.3,.7,.3,1) both; }}
    .hero .unspool {{ stroke-dashoffset: 101; animation: drawin 1.2s ease-in-out 2.4s both, loopUnspool 12s ease-in-out 6s infinite; }}
    .hero .box1 .rib-h {{ stroke-dashoffset: 101; animation: drawin .7s ease-in-out 3.2s both, loopRibH 12s ease-in-out 6s infinite; }}
    .hero .box1 .rib-v {{ stroke-dashoffset: 101; animation: drawin .7s ease-in-out 3.6s both, loopRibV 12s ease-in-out 6s infinite; }}
    .hero .box2 .rib2 {{ stroke-dashoffset: 101; animation: drawin .9s ease-in-out 3.9s both, loopRibV 12s ease-in-out 6s infinite; }}
    .hero .bow {{ opacity: 0; animation: bloom .7s cubic-bezier(.3,1.6,.4,1) both, loopBow 12s ease-in-out 6s infinite; }}
    .hero .string {{ stroke-dashoffset: 101; animation: drawin .8s ease-in-out 4.5s both; }}
    .hero .tag {{ opacity: 0; animation: swingin 1.4s cubic-bezier(.2,.8,.3,1) 4.6s both, pendulum 5s ease-in-out 6s infinite; }}
    .hero .script {{ stroke-dashoffset: 101; animation: drawin 1.3s ease-in-out 5s both; }}
    .hero .quill {{ stroke-dashoffset: 101; animation: drawin 1.1s ease-in-out both; }}
    .hero .q1 {{ animation-delay: 5s }} .hero .q2 {{ animation-delay: 5.4s }} .hero .q3 {{ animation-delay: 5.8s }} .hero .q4 {{ animation-delay: 6.1s }}
    .hero .spk {{ opacity: 0; animation: twinkle2 ease-in-out infinite; }}
    .herowrap::after, .frame::after {{ animation: sweep 10s ease-in-out 7s infinite; }}
    .btn::after {{ animation: sweep 9s ease-in-out 8s infinite; }}
    .strip .draw path {{ stroke-dashoffset: 101; animation: drawin 1.6s ease-out 1.5s both; }}
    .gifticon .draw path {{ stroke-dashoffset: 101; animation: drawin 1.6s ease-out 2.2s both; }}
    h1, .when {{ background: linear-gradient(110deg, var(--ink) 40%, #6E7CD8 50%, var(--ink) 60%); background-size: 260% 100%; -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent; animation: lift .8s ease-out both, sheen 9s ease-in-out 6s infinite; }}
    h1 span {{ -webkit-text-fill-color: var(--ink-soft); }}
    .eyebrow, .sub, h1, .orn, .when, .where, .strip, .note, .actions {{ animation: lift .8s ease-out both; }}
    .eyebrow {{ animation-delay: .35s }} .sub {{ animation-delay: .45s }} h1 {{ animation-delay: .55s }} .orn {{ animation-delay: .7s }}
    .when {{ animation-delay: .8s }} .where {{ animation-delay: .9s }} .strip {{ animation-delay: 1s }} .note {{ animation-delay: 1.1s }} .actions {{ animation-delay: 1.25s }}
    .rsvp {{ animation: lift .8s ease-out 1.4s both; }}
  }}
  @keyframes fall {{ 0% {{ opacity: 0; transform: translate(0, 0) rotate(0deg) }} 8% {{ opacity: .85 }} 92% {{ opacity: .85 }} 100% {{ opacity: 0; transform: translate(var(--sx, 40px), 115vh) rotate(var(--rot, 300deg)) }} }}
  @keyframes bubble {{ 0% {{ opacity: 0; transform: translateY(5px) scale(.6) }} 30% {{ opacity: .9 }} 100% {{ opacity: 0; transform: translateY(-9px) scale(1.1) }} }}
  @keyframes burst {{ 0% {{ opacity: 0; transform: translate(0,0) scale(.4) }} 25% {{ opacity: 1 }} 100% {{ opacity: 0; transform: translate(var(--bx), var(--by)) scale(1) }} }}
  /* the ribbon cycle: hold · bow away · bands unwrap · ribbon back on the spool · pause · unspool · wrap · bow blooms */
  @keyframes loopBow {{ 0%,36% {{ opacity: 1; transform: scale(1) }} 40%,76% {{ opacity: 0; transform: scale(0) }} 82%,100% {{ opacity: 1; transform: scale(1) }} }}
  @keyframes loopRibV {{ 0%,38% {{ stroke-dashoffset: 0 }} 44%,71% {{ stroke-dashoffset: 101 }} 76%,100% {{ stroke-dashoffset: 0 }} }}
  @keyframes loopRibH {{ 0%,42% {{ stroke-dashoffset: 0 }} 47%,67% {{ stroke-dashoffset: 101 }} 72%,100% {{ stroke-dashoffset: 0 }} }}
  @keyframes loopUnspool {{ 0%,46% {{ stroke-dashoffset: 0 }} 52%,60% {{ stroke-dashoffset: 101 }} 68%,100% {{ stroke-dashoffset: 0 }} }}
  @keyframes loopBurst {{ 0%,80% {{ opacity: 0; transform: translate(0,0) scale(.4) }} 82% {{ opacity: 1 }} 89%,100% {{ opacity: 0; transform: translate(var(--bx), var(--by)) scale(1) }} }}
  @keyframes appear {{ from {{ opacity: 0 }} to {{ opacity: 1 }} }}
  @keyframes drawin {{ to {{ stroke-dashoffset: 0 }} }}
  @keyframes swayz {{ 0%,100% {{ transform: rotate(0deg) }} 50% {{ transform: rotate(1.8deg) }} }}
  @keyframes settle {{ from {{ opacity: 0; transform: scale(1.22) }} to {{ opacity: 1; transform: scale(1) }} }}
  @keyframes lightup {{ from {{ opacity: 0 }} 60% {{ opacity: 1 }} to {{ opacity: 1 }} }}
  @keyframes twinkle {{ 0%,100% {{ opacity: .25; transform: scale(.75) }} 50% {{ opacity: .7; transform: scale(1.15) }} }}
  @keyframes twinkle2 {{ 0%,100% {{ opacity: .1; transform: scale(.5) rotate(0deg) }} 50% {{ opacity: 1; transform: scale(1.1) rotate(25deg) }} }}
  @keyframes bokdrift {{ from {{ transform: translate(0,0) }} to {{ transform: translate(var(--dx), var(--dy)) }} }}
  @keyframes sprinkle {{ from {{ opacity: 0; transform: translateY(-14px) }} 70% {{ opacity: 1 }} to {{ opacity: 1; transform: translateY(0) }} }}
  @keyframes bloom {{ from {{ opacity: 0; transform: scale(0) }} to {{ opacity: 1; transform: scale(1) }} }}
  @keyframes swingin {{ from {{ opacity: 0; transform: rotate(-16deg) }} 30% {{ opacity: 1 }} to {{ opacity: 1; transform: rotate(0deg) }} }}
  @keyframes pendulum {{ 0%,100% {{ opacity: 1; transform: rotate(0deg) }} 50% {{ opacity: 1; transform: rotate(2.4deg) }} }}
  @keyframes orb {{ from {{ transform: translate(0,0) scale(1) }} to {{ transform: translate(var(--mx), var(--my)) scale(1.12) }} }}
  @keyframes sweep {{ 0% {{ background-position: 120% 0 }} 30%,100% {{ background-position: -120% 0 }} }}
  @keyframes sheen {{ 0%,100% {{ background-position: 120% 0 }} 50% {{ background-position: -120% 0 }} }}
  @keyframes lift {{ from {{ opacity: 0; transform: translateY(8px) }} to {{ opacity: 1; transform: none }} }}
  @media (max-width: 340px) {{ .row2 {{ grid-template-columns: 1fr; }} }}
  @media (min-width: 900px) {{
    body {{ padding: 28px 24px; }}
    .wrap {{ max-width: 720px; gap: 20px; }}
    .frame {{ padding: 24px 40px 32px; }}
    .herowrap {{ max-width: 440px; }}
    h1 {{ font-size: 56px; }}
    .note {{ max-width: 56ch; font-size: 17px; }}
    .actions {{ grid-template-columns: 1fr 1fr 1fr; align-items: end; gap: 10px; max-width: 520px; margin-inline: auto; }}
    .actions .lbl {{ grid-column: 1 / -1; }}
    .actions .row2, #cal-wrap {{ display: contents; }}
    #map {{ margin: 0; }}
    .actions:has(> #cal-wrap[hidden]) {{ grid-template-columns: 1fr; justify-items: center; }}
    .rsvp {{ padding: 30px 40px 28px; }}
  }}
</style>
</head>
<body>
<div class="orbs" aria-hidden="true">
  <i class="orb" style="width:180px;height:180px;left:-40px;top:8%;--mx:30px;--my:40px;--t:18s"></i>
  <i class="orb" style="width:120px;height:120px;right:-20px;top:22%;--mx:-26px;--my:30px;--t:14s;--d:-5s"></i>
  <i class="orb" style="width:220px;height:220px;left:55%;top:60%;--mx:-40px;--my:-30px;--t:20s;--d:-9s;opacity:.4"></i>
  <i class="orb" style="width:90px;height:90px;left:10%;top:72%;--mx:24px;--my:-22px;--t:12s;--d:-3s"></i>
</div>
{DRIFT}
<div class="wrap">
  <section class="invite" aria-label="Invitation">
    {GLITTER}
    <div class="frame">
      <i class="cnr tl"></i><i class="cnr tr"></i><i class="cnr bl"></i><i class="cnr br"></i>
      {CORNERS}
      <div class="herowrap" aria-hidden="true">{HERO}</div>
      <p class="eyebrow" id="eyebrow"></p>
      <p class="sub" id="sub"></p>
      <h1 id="title"></h1>
      <div class="orn" aria-hidden="true"><svg viewBox="0 0 16 12" fill="none" stroke="currentColor" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"><path d="M3 5.5h10v5.5H3z M8 5.5v5.5 M8 5.5C6 1.5 3 2.5 5 4.5c1 1 2.5 1 3 1 2-4 5-3 3-1-1 1-2.5 1-3 1"/></svg></div>
      <p class="when" id="when"></p>
      <p class="where" id="where"></p>
      {STRIP}
      <p class="note" id="note"></p>
      <div class="actions">
        <div id="cal-wrap" class="actions" style="margin-top:0">
          <div class="lbl">Add to calendar</div>
          <div class="row2">
            <a class="pill" id="cal-google" href="#" target="_blank" rel="noopener">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>Google
            </a>
            <a class="pill" id="cal-ics" href="#">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>Apple
            </a>
          </div>
        </div>
        <a class="pill" id="map" href="#" target="_blank" rel="noopener">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21s7-6.2 7-11a7 7 0 1 0-14 0c0 4.8 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>Open in Maps
        </a>
      </div>
    </div>
  </section>
  <section class="rsvp" aria-label="Booking">
    {PANEL_ICON}
    <h2 id="book-h">Reserve your seat</h2>
    <p class="price" id="price" hidden></p>
    <ul class="incl" id="incl"></ul>
    <a class="btn" id="book-btn" href="#" target="_blank" rel="noopener">Reserve your seat</a>
    <p class="hint" id="book-hint"></p>
  </section>
  <p class="foot" id="foot"></p>
  <p class="credit"><a href="https://1294962213sh.github.io/invites/?ref=wandwillow" target="_blank" rel="noopener">&#10022; Invitation by Invite as Art</a></p>
</div>
<script>
/* ========= EVENT SETTINGS — edit these for the next event ========= */
const EVENT = {{
  title: "{EVENT['title']}",
  subtitle: "{EVENT['subtitle']}",
  eyebrow: "{EVENT['eyebrow']}",
  sub: "{EVENT['sub']}",
  start: "{EVENT['start']}",                 // local time; empty = calendar buttons hidden
  end:   "{EVENT['end']}",
  tz:    "{EVENT['tz']}",
  dateLabel: "{EVENT['dateLabel']}",
  address: "{EVENT['address']}",
  addressDisplay: "{EVENT['addressDisplay']}",
  details: "{EVENT['details']}",
  bookUrl: "{EVENT['bookUrl']}",             // the registration page on wandandwillowevents.com
  bookLabel: "{EVENT['bookLabel']}",
  price: "{EVENT['price']}",                 // e.g. "<b>$95</b> per guest"; empty = hidden
  includes: {EVENT['includes']!r},
  hint: "{EVENT['hint']}",
  siteName: "{EVENT['siteName']}",
  analyticsId: "{EVENT['analyticsId']}",     // Invite as Art's shared Analytics property; empty = no tracking
}};
/* ================================================================== */
const $ = id => document.getElementById(id);
const stamp = s => s.replace(/[-:]/g, "");
const unamp = s => s.replace(/&amp;/g, "&");
$("title").innerHTML = EVENT.title + (EVENT.subtitle ? "<span>" + EVENT.subtitle + "</span>" : "");
$("eyebrow").innerHTML = EVENT.eyebrow; $("eyebrow").hidden = !EVENT.eyebrow;
$("sub").innerHTML = EVENT.sub; $("sub").hidden = !EVENT.sub;
$("when").textContent = EVENT.dateLabel;
$("where").innerHTML = EVENT.addressDisplay || EVENT.address || "Address to follow";
$("note").innerHTML = EVENT.details;
$("foot").textContent = unamp(EVENT.eyebrow);
document.title = unamp(EVENT.title) + " · " + EVENT.siteName;
$("map").hidden = !EVENT.address;
if (EVENT.address) $("map").href = "https://maps.google.com/?q=" + encodeURIComponent(EVENT.address);
// ---- calendar buttons (Google link + Apple/Outlook .ics built from EVENT); hidden until there's a date
if (!EVENT.start || !EVENT.end) {{ $("cal-wrap").hidden = true; }} else {{
  const CREDIT = "Invitation by Invite as Art · https://1294962213sh.github.io/invites/?ref=calendar";
  const plain = EVENT.details.replace(/<br>/g, " ").replace(/<[^>]+>/g, "");
  const title = unamp(EVENT.title) + " · " + unamp(EVENT.subtitle);
  $("cal-google").href = "https://calendar.google.com/calendar/render?action=TEMPLATE&text=" + encodeURIComponent(title)
    + "&dates=" + stamp(EVENT.start) + "/" + stamp(EVENT.end) + "&ctz=" + encodeURIComponent(EVENT.tz)
    + "&location=" + encodeURIComponent(EVENT.address) + "&details=" + encodeURIComponent(plain + "\\n\\n" + CREDIT);
  const ics = s => String(s).replace(/\\\\/g, "\\\\\\\\").replace(/;/g, "\\\\;").replace(/,/g, "\\\\,").replace(/\\n/g, "\\\\n");
  const utc = d => new Date(d).toISOString().replace(/[-:]/g, "").replace(/\\.\\d{{3}}/, "");
  const loc = s => String(s).slice(0, 19).replace(/[-:]/g, "");
  const lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Invite as Art//EN", "BEGIN:VEVENT",
    "UID:" + title.replace(/\\W+/g, "-").toLowerCase() + "@inviteasart",
    "DTSTAMP:" + utc(new Date()), "DTSTART;TZID=" + EVENT.tz + ":" + loc(EVENT.start), "DTEND;TZID=" + EVENT.tz + ":" + loc(EVENT.end),
    "SUMMARY:" + ics(title), "LOCATION:" + ics(EVENT.address),
    "DESCRIPTION:" + ics(plain + "\\n\\n" + CREDIT), "URL:" + location.origin + location.pathname,
    "END:VEVENT", "END:VCALENDAR"];
  const a = $("cal-ics");
  a.href = "data:text/calendar;charset=utf-8," + encodeURIComponent(lines.join("\\r\\n"));
  a.download = title.replace(/\\W+/g, "-").toLowerCase() + ".ics";
}}
// ---- booking panel + optional open/tap counting
(function () {{
  let track = function () {{}};
  let me = false;   // open once with ?me=1 and this browser is never counted
  try {{ const q = new URLSearchParams(location.search); if (q.get("me") === "1") localStorage.setItem("iaa_me", "1"); if (q.get("me") === "0") localStorage.removeItem("iaa_me"); me = localStorage.getItem("iaa_me") === "1"; }} catch (e) {{}}
  if (EVENT.analyticsId && !me) {{
    const s = document.createElement("script"); s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + EVENT.analyticsId; document.head.appendChild(s);
    window.dataLayer = window.dataLayer || []; function gtag() {{ dataLayer.push(arguments); }}
    gtag("js", new Date()); gtag("config", EVENT.analyticsId, {{ page_title: unamp(EVENT.title) + " · " + EVENT.siteName }});
    track = (name, params) => gtag("event", name, params || {{}});
  }}
  $("price").innerHTML = EVENT.price || ""; $("price").hidden = !EVENT.price;
  $("incl").innerHTML = (EVENT.includes || []).map(t => "<li>" + t + "</li>").join("");
  $("book-hint").textContent = EVENT.hint || "";
  const b = $("book-btn"); b.href = EVENT.bookUrl; b.textContent = EVENT.bookLabel || "Reserve your seat";
  b.addEventListener("click", () => track("reserve_click"));
}})();
</script>
</body>
</html>
'''

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(page, encoding="utf-8")
print(f"wrote {OUT} ({len(page.encode())/1024:.1f} KB)")
