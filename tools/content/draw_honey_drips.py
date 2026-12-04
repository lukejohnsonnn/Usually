# Pixel-art honey drips: a band of honey with rounded, shaded teardrop drips.
import sys, urllib.parse
from PIL import Image
RIM, HI, MAIN, MID, SHADE, DARK, GLINT = "#9a6400", "#ffe766", "#ffd60a", "#f5b400", "#d99200", "#a86a00", "#fff8d6"
def tile(W, band, drips):
    g = [[None] * W for _ in range(40)]
    for x in range(W):
        g[0][x] = RIM                       # the edge it hangs from
        for y in range(1, band): g[y][x] = MAIN
        g[1][x] = HI if (x // 3) % 4 != 3 else MAIN   # glossy streaks along the top
        g[band - 1][x] = MID
    for (cx, w, L) in drips:            # centre x, neck width, length below the band
        top = band
        for y in range(top, top + L):   # the neck, narrowing slightly
            t = (y - top) / max(1, L)
            ww = max(2, round(w - t * 1.2))
            x0 = cx - ww // 2
            for x in range(x0, x0 + ww): g[y][x] = MAIN
            g[y][x0] = HI if ww > 2 else MAIN
            g[y][x0 + ww - 1] = SHADE
        # a shoulder where the drip pulls away from the band
        for x in range(cx - w // 2 - 2, cx - w // 2 + w + 2):
            if 0 <= x < W: g[top][x] = MID if g[top][x] is None else g[top][x]
        for x in range(cx - w // 2 - 1, cx - w // 2 + w + 1):
            if 0 <= x < W and g[top][x] in (None, MID): g[top][x] = MAIN
        r = max(2, w // 2 + 1)          # the round drop at the bottom
        by = top + L + r - 1
        for y in range(by - r, by + r + 1):
            for x in range(cx - r - 1, cx + r + 2):
                if (x - cx + 0.5) ** 2 + (y - by) ** 2 <= (r + 0.3) ** 2 and 0 <= x < W:
                    g[y][x] = MAIN
        # shading on the drop: shade right/bottom, highlight + glint upper-left, dark rim underneath
        for y in range(by - r, by + r + 1):
            row = [x for x in range(W) if g[y][x] and abs(x - cx) <= r + 1]
            if row and y >= by: g[y][max(row)] = SHADE
        bottom = max(y for y in range(40) for x in range(cx - r - 1, cx + r + 2) if 0 <= x < W and g[y][x])
        for x in range(cx - r - 1, cx + r + 2):
            if 0 <= x < W and g[bottom][x]: g[bottom][x] = DARK
            if 0 <= x < W and g[bottom - 1][x] == MAIN and abs(x - cx) >= r - 1: g[bottom - 1][x] = SHADE
        g[by - 1][cx - 1] = GLINT; g[by][cx - 1] = HI
    H = max(y for y in range(40) for x in range(W) if g[y][x]) + 1
    return g[:H], W, H
def svg(g, W, H):
    out = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}' shape-rendering='crispEdges'>"]
    by = {}
    for y, row in enumerate(g):
        x = 0
        while x < W:
            c = row[x]
            if c is None: x += 1; continue
            x1 = x
            while x1 < W and row[x1] == c: x1 += 1
            by.setdefault(c, []).append(f"M{x} {y}h{x1 - x}v1h-{x1 - x}z"); x = x1
    for c, ps in by.items(): out.append(f"<path fill='{c}' d='{''.join(ps)}'/>")
    out.append("</svg>"); return "".join(out)
def png(g, W, H, path, s=8):
    im = Image.new("RGBA", (W * s, H * s), (17, 13, 4, 255))
    for y, row in enumerate(g):
        for x, c in enumerate(row):
            if c:
                for dy in range(s):
                    for dx in range(s): im.putpixel((x * s + dx, y * s + dy), tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,))
    im.save(path)
card = tile(56, 4, [(8, 4, 3), (20, 3, 1), (31, 5, 6), (44, 3, 2), (51, 3, 0)])
mast = tile(72, 3, [(8, 3, 2), (21, 4, 5), (36, 3, 1), (49, 5, 7), (63, 3, 3)])
SP = sys.argv[1]
for name, (g, W, H) in (("card", card), ("mast", mast)):
    open(f"{SP}/drip/{name}.svg", "w").write(svg(g, W, H)); png(g, W, H, f"{SP}/drip/{name}.png")
    print(name, W, H, len(urllib.parse.quote(svg(g, W, H))))
