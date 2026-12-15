#!/usr/bin/env python3
"""Prepare print covers at exact A4 300 DPI (2480 x 3508 px).

Front: load raw_cover.png (or 'Cover page.png'), width-fit scale to 2480 px,
crop a 3508 px window, paint the bottom-right watermark icon region
(x > 88%, y > 90%) with the sampled navy background, and redraw the blueprint
grid lines through the patch so no seam shows. Also copies the roadmap figure
to fig_00_roadmap.png (name used by the Phase 4B compiler front-matter).

Back: compose a matching midnight-navy back cover (#0F172A) with copper-gold
(#D97706) and cyan (#0EA5E9) accents, overview text, feature bullets, a
scannable companion-portal QR (bottom-left) and a white ISBN barcode box
(bottom-right, pending-registration placeholder).
"""
import shutil
import sys
from pathlib import Path

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
sys.path.insert(0, str(BASE / "08_FINAL_BOOK_BUILD" / ".pylibs"))
COVER = BASE / "06_BOOK_ASSETS" / "cover"
FIG = BASE / "06_BOOK_ASSETS" / "figures"
NAVY = (15, 23, 42)        # #0F172A
GOLD = (217, 119, 6)       # #D97706
CYAN = (14, 165, 233)      # #0EA5E9
W, H = 2480, 3508
PORTAL_URL = "https://pulkit2393.github.io/fundamentals-ee"


def find_raw() -> Path:
    for name in ("raw_cover.png",):
        p = COVER / name
        if p.exists():
            return p
    alt = BASE / "Cover page.png"
    if alt.exists():
        return alt
    return COVER / "cover_front_300dpi.png"


def grid_positions(img, axis):
    """Detect faint grid line positions along one axis from an empty band."""
    import numpy as np
    a = np.asarray(img.convert("L"), dtype=float)
    h, w = a.shape
    if axis == "x":      # vertical lines: profile over rows 62%-72% height
        band = a[int(h * 0.62):int(h * 0.72), :]
        prof = band.mean(axis=0)
    else:                # horizontal lines: profile over cols 3%-10% width
        band = a[:, int(w * 0.03):int(w * 0.10)]
        prof = band.mean(axis=1)
    thr = prof.mean() + (prof.max() - prof.mean()) * 0.45
    idx = [i for i, v in enumerate(prof) if v > thr]
    groups = []
    for i in idx:
        if groups and i - groups[-1][-1] <= 3:
            groups[-1].append(i)
        else:
            groups.append([i])
    return [int(sum(g) / len(g)) for g in groups]


def clean_front() -> Path:
    from PIL import Image, ImageDraw
    src = find_raw()
    img = Image.open(src).convert("RGB")
    scale = W / img.width
    scaled = img.resize((W, round(img.height * scale)), Image.LANCZOS)
    y0 = int(scaled.height * 0.10)
    y0 = max(0, min(y0, scaled.height - H))
    canvas = scaled.crop((0, y0, W, y0 + H)).copy()

    # Sampled navy background (median of patch neighbourhood just left of rect)
    import numpy as np
    arr = np.asarray(canvas)
    x1, y1 = int(W * 0.88), int(H * 0.90)
    neigh = arr[y1:y1 + 200, x1 - 220:x1 - 20].reshape(-1, 3)
    navy = tuple(int(np.median(neigh[:, c])) for c in range(3))

    draw = ImageDraw.Draw(canvas)
    draw.rectangle([x1, y1, W, H], fill=navy)

    # Redraw grid lines through the patch (positions detected pre-paint would be
    # ideal; detect from the band left of the patch instead).
    band_img = canvas.crop((0, int(H * 0.62), x1 - 10, int(H * 0.72)))
    # vertical lines: extrapolate period from detected lines left of patch
    bw = band_img.width
    prof_src = Image.open(src).convert("RGB")
    # detect on the final canvas BEFORE paint is unavailable now; use scaled src grid:
    # vertical spacing in source ~85px -> final spacing:
    spacing_x = 85 * scale
    # anchor: last detected line left of patch from band profile
    import numpy as np
    band = np.asarray(band_img.convert("L"), dtype=float)
    colprof = band.mean(axis=0)
    thr = colprof.mean() + (colprof.max() - colprof.mean()) * 0.45
    xs = [i for i, v in enumerate(colprof) if v > thr]
    groups = []
    for i in xs:
        if groups and i - groups[-1][-1] <= 3:
            groups[-1].append(i)
        else:
            groups.append([i])
    centers = [int(sum(g) / len(g)) for g in groups]
    line_color = tuple(int(v) for v in arr[int(H * 0.66), centers[-1]]) if centers else (70, 90, 120)
    vx = [c for c in centers if c >= x1]
    if centers:
        nxt = centers[-1] + spacing_x
        while nxt < W:
            vx.append(int(nxt))
            nxt += spacing_x
    for x in vx:
        draw.line([(x, y1), (x, H)], fill=line_color, width=2)
    # horizontal lines: period from row band left strip
    left_strip = canvas.crop((int(W * 0.03), y1 - int(H * 0.30), int(W * 0.10), y1))
    rowprof = np.asarray(left_strip.convert("L"), dtype=float).mean(axis=1)
    thr_y = rowprof.mean() + (rowprof.max() - rowprof.mean()) * 0.45
    ys = [i for i, v in enumerate(rowprof) if v > thr_y]
    hgroups = []
    for i in ys:
        if hgroups and i - hgroups[-1][-1] <= 3:
            hgroups[-1].append(i)
        else:
            hgroups.append([i])
    hcenters = [int(sum(g) / len(g)) + (y1 - int(H * 0.30)) for g in hgroups]
    spacing_y = spacing_x
    hy = [c for c in hcenters if c >= y1]
    if hcenters:
        nxt = hcenters[-1] + spacing_y
        while nxt < H:
            hy.append(int(nxt))
            nxt += spacing_y
    for y in hy:
        draw.line([(x1, y), (W, y)], fill=line_color, width=2)

    # --- Repairs: phasor sequence labels, tau label, badge -------------------
    try:
        repair_artwork(canvas)
    except Exception as exc:  # never lose the cleaned cover over a repair miss
        print(f"WARNING: artwork repair skipped: {exc}")

    out = COVER / "cover_front_300dpi.png"
    canvas.save(out, dpi=(300, 300))
    print(f"front cover -> {out} {canvas.size} scale={scale:.3f} y0={y0} patch=({x1},{y1}) navy={navy}")
    return out


def _ring_median(arr, x0, y0, x1, y1):
    """Median colour of the border ring just outside a rect (local bg sample)."""
    import numpy as np
    ring = np.concatenate([
        arr[max(0, y0 - 8):y0, x0:x1].reshape(-1, 3),
        arr[y1:y1 + 8, x0:x1].reshape(-1, 3),
        arr[y0:y1, max(0, x0 - 8):x0].reshape(-1, 3),
        arr[y0:y1, x1:x1 + 8].reshape(-1, 3),
    ])
    return tuple(int(np.median(ring[:, c])) for c in range(3))


def _glyph_component(arr, x0, y0, x1, y1, pred, expect_xy, tol=115, max_w=100, min_fill=0.16):
    """Merge glyph-sized connected components near expect_xy (letters of a label
    are separate components; arrow shafts/dashed rules are long thin components
    excluded by bbox width and fill ratio). Returns (bbox, mask, origin)."""
    import numpy as np
    sub = arr[y0:y1, x0:x1].astype(int)
    mask = pred(sub[:, :, 0], sub[:, :, 1], sub[:, :, 2])
    h, w = mask.shape
    seen = np.zeros_like(mask)
    comps = []
    for sy in range(h):
        for sx in range(w):
            if not mask[sy, sx] or seen[sy, sx]:
                continue
            stack, pts = [(sy, sx)], []
            seen[sy, sx] = True
            while stack:
                cy, cx = stack.pop()
                pts.append((cy, cx))
                for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    ny, nx = cy + dy, cx + dx
                    if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        stack.append((ny, nx))
            if len(pts) < 25:
                continue
            ys = [p[0] for p in pts]
            xs = [p[1] for p in pts]
            bw, bh = max(xs) - min(xs) + 1, max(ys) - min(ys) + 1
            if bw > max_w or bh > max_w or len(pts) / (bw * bh) < min_fill:
                continue
            cx = x0 + sum(xs) / len(xs)
            cy = y0 + sum(ys) / len(ys)
            dist = abs(cx - expect_xy[0]) + abs(cy - expect_xy[1])
            comps.append((dist, pts, (min(xs) + x0, min(ys) + y0, max(xs) + x0, max(ys) + y0)))
    comps.sort(key=lambda c: c[0])
    chosen = [c for c in comps if c[0] <= tol]
    if not chosen and comps:
        chosen = comps[:1]
    if not chosen:
        return None
    pmask = np.zeros((y1 - y0, x1 - x0), dtype=bool)
    allpts = []
    for _, pts, _ in chosen:
        allpts += pts
        for py, px in pts:
            pmask[py, px] = True
    bbox = (min(p[1] for p in allpts) + x0, min(p[0] for p in allpts) + y0,
            max(p[1] for p in allpts) + x0, max(p[0] for p in allpts) + y0)
    return bbox, pmask, (x0, y0)


def _row_fill_rect(canvas, rect, margin=25):
    import numpy as np
    x0, y0, x1, y1 = rect
    arr = np.asarray(canvas).astype(int)
    patch = arr[y0:y1, x0:x1].copy()
    for i, y in enumerate(range(y0, y1)):
        seg = np.concatenate([arr[y, max(0, x0 - margin):x0],
                              arr[y, x1:x1 + margin]])
        patch[i, :] = np.median(seg, axis=0)
    canvas.paste(__import__("PIL.Image", fromlist=["Image"]).fromarray(
        patch.astype(np.uint8)), (x0, y0))


def _inpaint_rect(canvas, rect, shift=40, thresh=300):
    """Fill rect from the strip above, masking bright curve/shaft pixels in the
    donor strip to the local trimmed background (grid lines, sum<300, survive)."""
    import numpy as np
    x0, y0, x1, y1 = rect
    arr = np.asarray(canvas)
    ring = np.concatenate([
        arr[max(0, y0 - 9):y0, x0:x1].reshape(-1, 3),
        arr[y1:y1 + 9, x0:x1].reshape(-1, 3),
        arr[y0:y1, max(0, x0 - 9):x0].reshape(-1, 3),
        arr[y0:y1, x1:x1 + 9].reshape(-1, 3),
    ]).astype(int)
    lum = ring.sum(axis=1)
    bg = np.array([np.median(ring[lum <= np.quantile(lum, 0.7)][:, c]) for c in range(3)])
    patch = arr[y0 - shift:y1 - shift, x0:x1].astype(int).copy()
    bright = (patch.sum(axis=2) > thresh) | ((patch[:, :, 2] > patch[:, :, 0] + 40) & (patch[:, :, 2] > patch[:, :, 1] + 20))
    patch[bright] = bg
    canvas.paste(__import__("PIL.Image", fromlist=["Image"]).fromarray(
        patch.astype(np.uint8)), (x0, y0))


def _erase_component(canvas, arr, got, dilate=4):
    """Paint only the (dilated) component pixels with the local ring-median bg."""
    import numpy as np
    from PIL import ImageDraw
    (bx0, by0, bx1, by1), pmask, (x0, y0) = got
    bg = _ring_median(arr, bx0 - 9, by0 - 9, bx1 + 9, by1 + 9)
    h, w = pmask.shape
    dil = pmask.copy()
    for _ in range(dilate):
        dil[1:, :] |= dil[:-1, :]
        dil[:-1, :] |= dil[1:, :]
        dil[:, 1:] |= dil[:, :-1]
        dil[:, :-1] |= dil[:, 1:]
    # trimmed background: exclude bright grid/tick pixels from the ring sample
    ring = np.concatenate([
        arr[max(0, by0 - 9):by0, bx0:bx1].reshape(-1, 3),
        arr[by1:by1 + 9, bx0:bx1].reshape(-1, 3),
        arr[by0:by1, max(0, bx0 - 9):bx0].reshape(-1, 3),
        arr[by0:by1, bx1:bx1 + 9].reshape(-1, 3),
    ]).astype(int)
    lum = ring.sum(axis=1)
    bg = tuple(int(np.median(ring[lum <= np.quantile(lum, 0.7)][:, c])) for c in range(3))
    patch = np.asarray(canvas)[y0:y0 + h, x0:x0 + w].copy()
    patch[dil] = bg
    canvas.paste(__import__("PIL.Image", fromlist=["Image"]).fromarray(patch), (x0, y0))
    return bg


def repair_artwork(canvas):
    """Fix three cover-art defects in place:
    1. Three-phase phasor labels -> positive R-Y-B sequence (Ia at 0 deg,
       Ic at 120 deg, Ib at 240 deg); art had Ib at 0 deg / Ia at 120 deg.
    2. Damped-oscillation label tau = L/R -> tau = 2L/R (envelope alpha = R/2L).
    3. Bottom-right badge: extend box, redraw full 'SYMPY VERIFIED' text.
    """
    import numpy as np
    from PIL import ImageDraw, ImageFont
    arr = np.asarray(canvas)
    draw = ImageDraw.Draw(canvas)
    serif_it = BASE / "assets" / "fonts" / "static" / "SourceSerif4-Italic.ttf"
    inter_b = BASE / "assets" / "fonts" / "static" / "Inter-Bold.ttf"

    def orange_pred(r, g, b):
        return (r > 150) & (g > 70) & (g < 170) & (b < 90)

    # --- 1. phasor labels: (search rect, new text, expected glyph centre).
    # Component-wise erase so orange arrow shafts inside the search rect survive.
    jobs = [
        ((1267, 1792, 1369, 1880), "Ia", (1318, 1846), 0),    # 0-degree arrow (was Ib)
        ((1022, 1665, 1123, 1778), "Ic", (1072, 1721), 0),    # 120-degree arrow (was Ia)
        ((970, 1964, 1072, 2078), "Ib", (1021, 2021), -38),   # 240-degree arrow (was Ic)
        ((1062, 1712, 1112, 1772), "", (1087, 1742), 0),     # erase remnant speck
    ]
    pending = []
    for (x0, y0, x1, y1), new_text, expect, dx in jobs:
        got = _glyph_component(arr, x0, y0, x1, y1, orange_pred, expect)
        if not got:
            print(f"WARNING: phasor label not found in {(x0, y0, x1, y1)}")
            continue
        (bx0, by0, bx1, by1), pmask, (ox, oy) = got
        cols = arr[oy:oy + pmask.shape[0], ox:ox + pmask.shape[1]][pmask]
        # median over the darkest quartile (core glyph colour, not AA edges)
        lum = cols.sum(axis=1)
        core = cols[lum <= np.quantile(lum, 0.35)]
        glyph_color = tuple(int(np.median(core[:, c])) for c in range(3))
        pending.append((got, new_text, dx, glyph_color))
    # second remnant pass: crescent fragment right of the Ic label
    got2 = _glyph_component(arr, 1068, 1732, 1102, 1762, orange_pred, (1085, 1747), tol=60)
    if got2:
        pending.append((got2, "", 0, glyph_color))
    _speck_rect = (1092, 1736, 1114, 1762)
    for got, new_text, dx, glyph_color in pending:
        (bx0, by0, bx1, by1), pmask, (ox, oy) = got
        _erase_component(canvas, arr, got, dilate=2 if not new_text else 4)
        arr = np.asarray(canvas)
        if not new_text:
            print(f"phasor remnant erased at ({bx0},{by0})")
            continue
        fnt = ImageFont.truetype(str(serif_it), 64)
        draw.text((bx0 - 4 + dx, by0 - 10), new_text, font=fnt, fill=glyph_color)
        print(f"phasor label -> {new_text} at ({bx0},{by0}) color={glyph_color}")
    # inpaint the speck by copying the strip directly above it (keeps grid lines)
    _sx0, _sy0, _sx1, _sy1 = _speck_rect
    _strip = canvas.crop((_sx0, _sy0 - 40, _sx1, _sy1 - 40))
    canvas.paste(_strip, (_sx0, _sy0))
    print(f"phasor speck inpainted {_speck_rect} from above-strip")

    # --- 2. tau label ---------------------------------------------------------
    def light_pred(r, g, b):
        return (r > 130) & (g > 145) & (b > 165)
    got = _glyph_component(arr, 1750, 2130, 2150, 2310, light_pred, (1935, 2217),
                           tol=240, max_w=115)
    if got:
        (bx0, by0, bx1, by1), pmask, (ox, oy) = got
        cols = arr[oy:oy + pmask.shape[0], ox:ox + pmask.shape[1]][pmask]
        tcol = tuple(int(np.median(cols[:, c])) for c in range(3))
        # Recomposite the whole label zone from the strip above (clean grid +
        # dash phase preserved), then redraw clear of the dashed rule at
        # x~1803 so no dash segment slashes through the '2'.
        _rz = (bx0 - 12, by0 - 14, bx1 + 170, by1 + 50)
        _inpaint_rect(canvas, _rz, shift=-138)  # donor below, one grid period
        # redraw the dashed rule through the recomposited zone
        _dash_col = (150, 167, 187)
        for _dy in range(_rz[1], _rz[3], 28):
            draw.line([(_rz[0] + 47, _dy), (_rz[0] + 47, min(_dy + 14, _rz[3]))],
                      fill=_dash_col, width=3)
        fnt = ImageFont.truetype(str(serif_it), 70)
        draw.text((bx0 + 52, by0 - 12), "τ = 2L/R", font=fnt, fill=tcol)
        print(f"tau label -> 'tau = 2L/R' at ({bx0 + 52},{by0}) color={tcol}")
    else:
        print("WARNING: tau label not found")
    # Recomposite the whole Ib label zone (remnant loop overlaps the shaft, so
    # targeted erases notch it): donor-below inpaint, then redraw shaft,
    # arrowhead and the Ib label cleanly.
    _rz2 = (950, 1950, 1160, 2080)
    _inpaint_rect(canvas, _rz2, shift=138, thresh=200)  # donor above: clean bg (below has numerals)
    draw.line([(1135, 1877), (1042, 2074)], fill=(200, 120, 40), width=13)
    draw.polygon([(1038, 2078), (1056, 2054), (1062, 2084)], fill=(200, 120, 40))
    _fnt64 = ImageFont.truetype(str(serif_it), 64)
    draw.text((969, 1992), "Ib", font=_fnt64, fill=(194, 117, 36))
    print("Ib zone recomposited (shaft + arrowhead + label redrawn)")

    # --- 3. badge: extend box right, redraw full text --------------------------
    # Detect badge interior row: scan y=3350 for cyan border pixels.
    row = arr[3352].astype(int)
    cyan = (row[:, 2] > 170) & (row[:, 1] > 110) & (row[:, 0] < 130)
    xs = np.nonzero(cyan)[0]
    # caption text is also cyan; box borders are the long horizontal runs:
    # use the top border row instead (y ~3288): find by scanning column x=1900.
    col = arr[:, 1900].astype(int)
    cyan_col = (col[:, 2] > 170) & (col[:, 1] > 110) & (col[:, 0] < 130)
    ys = np.nonzero(cyan_col)[0]
    ys = [int(y) for y in ys if 3000 < y < 3480]
    if len(ys) >= 2:
        top, bottom = min(ys), max(ys)
        # box left/right from the top border row
        trow = arr[top].astype(int)
        tcyan = (trow[:, 2] > 170) & (trow[:, 1] > 110) & (trow[:, 0] < 130)
        txs = np.nonzero(tcyan)[0]
        left, right = int(txs.min()), int(txs.max())
        new_right = right + 210
        fill = tuple(int(np.median(arr[top + 20:bottom - 20, left + 30:left + 300].reshape(-1, 3)[:, c]))
                     for c in range(3))
        border = (56, 170, 240)
        draw.rectangle([left, top, new_right, bottom], fill=fill)
        for x0_ in (left, new_right):
            pass
        draw.rectangle([left, top, new_right, top + 4], fill=border)
        draw.rectangle([left, bottom - 4, new_right, bottom], fill=border)
        draw.rectangle([left, top, left + 4, bottom], fill=border)
        draw.rectangle([new_right - 4, top, new_right, bottom], fill=border)
        text = "14 INTERACTIVE LABS  •  SYMPY VERIFIED"
        size = 40
        while size > 18:
            fnt = ImageFont.truetype(str(inter_b), size)
            if draw.textlength(text, font=fnt) <= (new_right - left) - 70:
                break
            size -= 2
        tw = draw.textlength(text, font=fnt)
        ty = (top + bottom) / 2 - size * 0.36
        draw.text((left + ((new_right - left) - tw) / 2, ty), text, font=fnt, fill=border)
        # extend the gold rule above the badge to the new right edge
        grow = arr[top - 105].astype(int)
        gold = (grow[:, 0] > 150) & (grow[:, 1] > 70) & (grow[:, 1] < 170) & (grow[:, 2] < 90)
        gxs = np.nonzero(gold)[0]
        if len(gxs):
            gy = top - 105
            draw.line([(int(gxs.max()), gy), (new_right, gy)], fill=(217, 119, 6), width=5)
        print(f"badge extended: ({left},{top})-({right},{bottom}) -> right={new_right}, text size={size}")
    else:
        print("WARNING: badge box not detected")
    _clean_phasor_smudge(canvas)


def _clean_phasor_smudge(canvas):
    """Erase the dark recomposite rectangle left of the Ib shaft inside the
    three-phase phasor circle (faint smudge between Ib and Ia).

    Masked donor paste: donor from 276 px above (two grid periods, fully
    inside the circle), applied only where the patch is neither shaft-orange
    nor bright ink and the donor is not shaft-orange; mask feathered 2 px.
    Donor-stable, so reruns are no-ops.
    """
    import numpy as np
    from PIL import Image as _Img
    arr = np.asarray(canvas).astype(float)
    if arr.ndim != 3 or arr.shape[2] < 3:
        return
    x0, x1, y0, y1, dy = 1095, 1165, 1920, 2070, -276
    if y0 + dy < 0 or x1 > arr.shape[1] or y1 > arr.shape[0]:
        return
    patch = arr[y0:y1, x0:x1, :3]
    donor = arr[y0 + dy:y1 + dy, x0:x1, :3]

    def _oc(p):
        return (p[:, :, 0] > 150) & (p[:, :, 1] > 70) & (p[:, :, 1] < 170) & (p[:, :, 2] < 90)

    m = (~_oc(patch)) & (patch.max(axis=2) < 115) & (~_oc(donor))
    if not m.any():
        return
    mf = m.astype(float)
    for _ in range(2):
        mf = (np.roll(mf, 1, 0) + np.roll(mf, -1, 0) + np.roll(mf, 1, 1)
              + np.roll(mf, -1, 1) + 4 * mf) / 8
    out = arr.copy()
    out[y0:y1, x0:x1, :3] = np.clip(
        patch * (1 - mf[:, :, None]) + donor * mf[:, :, None], 0, 255)
    canvas.paste(_Img.fromarray(out.astype(np.uint8)), (0, 0))
    print("phasor-circle smudge cleaned (masked donor paste, dy=-276)")


def font(size, bold=False):
    from PIL import ImageFont
    candidates = []
    if bold:
        candidates += ["/System/Library/Fonts/Supplemental/Arial Bold.ttf",
                       "/Library/Fonts/Arial Unicode.ttf"]
    else:
        candidates += ["/System/Library/Fonts/Supplemental/Arial.ttf",
                       "/Library/Fonts/Arial Unicode.ttf"]
    for c in candidates:
        p = Path(c)
        if p.exists():
            return ImageFont.truetype(str(p), size)
    from PIL import ImageFont as IF
    return IF.load_default()


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        trial = f"{cur} {wd}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def make_back() -> Path:
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    margin = 190
    # faint blueprint grid
    for x in range(0, W, 124):
        d.line([(x, 0), (x, H)], fill=(24, 38, 64), width=1)
    for y in range(0, H, 124):
        d.line([(0, y), (W, y)], fill=(24, 38, 64), width=1)
    # gold rule top
    d.rectangle([margin, 150, W - margin, 162], fill=GOLD)
    y = 230
    f_title = font(104, bold=True)
    for line in wrap(d, "Fundamentals of Electrical Engineering", f_title, W - 2 * margin):
        d.text((margin, y), line, font=f_title, fill=(255, 255, 255))
        y += 128
    y += 18
    f_sub = font(46)
    for line in wrap(d, "First-Principles Theory, Electromechanical Systems & Interactive Circuit Labs",
                     f_sub, W - 2 * margin):
        d.text((margin, y), line, font=f_sub, fill=CYAN)
        y += 62
    y += 34
    d.rectangle([margin, y, margin + 420, y + 8], fill=GOLD)
    y += 64
    overview = [
        "This book teaches electrical engineering from first principles with zero prerequisites assumed. "
        "A dedicated toolkit chapter builds the mathematics, then circuit laws, network theorems, "
        "transients, phasors, resonance and three-phase systems carry the reader steadily to magnetic "
        "circuits, transformers and electromechanical machines.",
        "Every worked example was verified computationally before printing, every chapter ends with "
        "simulators and quizzes linked by QR code, and a complete laboratory manual with a formula "
        "handbook and answer key makes the book fully self-contained for examination and bench alike.",
    ]
    f_body = font(47)
    for para in overview:
        for line in wrap(d, para, f_body, W - 2 * margin):
            d.text((margin, y), line, font=f_body, fill=(226, 232, 240))
            y += 66
        y += 30
    y += 14
    d.rectangle([margin, y, margin + 420, y + 8], fill=GOLD)
    y += 66
    bullets = [
        "166 SymPy-Verified Worked Problems & Exercises",
        "27 Embedded QR Codes Linking to 14 Interactive Simulators & 13 Chapter Quizzes",
        "Aligned with AICTE Model Curriculum, CSVTU Bhilai, RTU Kota, IITs & NITs",
    ]
    f_bul = font(48)
    for b in bullets:
        for j, line in enumerate(wrap(d, b, f_bul, W - 2 * margin - 70)):
            prefix = "■  " if j == 0 else "    "
            d.text((margin, y), prefix, font=f_bul, fill=CYAN)
            d.text((margin + 46, y), line, font=f_bul, fill=(241, 245, 249))
            y += 66
        y += 12
    # Companion portal QR (bottom-left)
    import qrcode
    qr_img = qrcode.make(PORTAL_URL).convert("RGB").resize((560, 560))
    qx, qy = margin, H - 190 - 560 - 150
    d.rectangle([qx - 24, qy - 24, qx + 584, qy + 584], fill=(255, 255, 255))
    img.paste(qr_img, (qx, qy))
    f_cap = font(36, bold=True)
    cap = "Companion Portal"
    d.text((qx + 280 - d.textlength(cap, font=f_cap) / 2, qy + 600), cap, font=f_cap, fill=CYAN)
    f_url = font(32)
    d.text((qx + 280 - d.textlength(PORTAL_URL, font=f_url) / 2, qy + 648), PORTAL_URL, font=f_url,
           fill=(203, 213, 225))
    # ISBN barcode box (bottom-right, pending registration)
    bx1, by1 = W - margin - 820, H - 190 - 430
    bx2, by2 = W - margin, H - 190
    d.rectangle([bx1, by1, bx2, by2], fill=(255, 255, 255))
    digits = "97893XXXXXXX"
    x = bx1 + 90
    bar_y0, bar_y1 = by1 + 55, by2 - 130
    seed = 7
    for ch in digits + "0123456789":
        seed = (seed * 31 + ord(ch)) % 997
        bw = 4 + (seed % 13)
        if seed % 3:
            d.rectangle([x, bar_y0, x + bw, bar_y1], fill=(10, 10, 10))
        x += bw + 7
        if x > bx2 - 120:
            break
    f_isbn = font(40, bold=True)
    t1 = "ISBN: 978-93-XXXXX-XX-X"
    d.text(((bx1 + bx2) / 2 - d.textlength(t1, font=f_isbn) / 2, by2 - 105), t1, font=f_isbn, fill=(10, 10, 10))
    f_pend = font(34)
    t2 = "[Pending Registration]"
    d.text(((bx1 + bx2) / 2 - d.textlength(t2, font=f_pend) / 2, by2 - 58), t2, font=f_pend, fill=(71, 85, 105))
    f_auth = font(40, bold=True)
    auth = "Pulkit Tiwari  •  Interactive QR Edition"
    d.text((margin, qy - 96), auth, font=f_auth, fill=GOLD)

    out = COVER / "cover_back_300dpi.png"
    img.save(out, dpi=(300, 300))
    print(f"back cover -> {out} {img.size}")
    return out


def main():
    COVER.mkdir(parents=True, exist_ok=True)
    clean_front()
    make_back()
    for ext in ("png", "svg"):
        src = FIG / f"fig21_book_roadmap.{ext}"
        if src.exists():
            shutil.copy2(src, FIG / f"fig_00_roadmap.{ext}")
            print(f"roadmap copied -> fig_00_roadmap.{ext}")


if __name__ == "__main__":
    main()
