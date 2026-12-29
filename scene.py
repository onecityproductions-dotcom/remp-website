"""Original Tampa Bay illustration: the Skyway's yellow cables, a sunset made of the logo's arc, and the logo's rooflines."""


def pylon(x, top=62, deck=236):
    cables = "".join(f"M{x} {top + 10 + i * 9}L{x - 34 - i * 24} {deck}M{x} {top + 10 + i * 9}L{x + 34 + i * 24} {deck}" for i in range(7))
    return f'<path d="{cables}" stroke="#ffc531" stroke-width="2.5" fill="none"/><rect x="{x - 5}" y="{top}" width="10" height="{318 - top}" fill="#f4f8fc"/>'


def house(x, w, h, wall, roof, base=322, door="#0b2545", win="lit"):
    t = base - h; p = w * .42; s = 13; cx = x + w / 2
    win_ = win
    win = "".join(f'<rect class="{win_}" x="{cx - s - 2 + dx * (s + 4):.0f}" y="{t + 14 + dy * (s + 4):.0f}" width="{s}" height="{s}"/>' for dy in (0, 1) for dx in (0, 1))
    return (f'<rect x="{x}" y="{t}" width="{w}" height="{h}" fill="{wall}"/><path d="M{x - 11} {t + 1}L{cx} {t - p:.0f}L{x + w + 11} {t + 1}Z" fill="{roof}"/>'
            f'{win}<rect x="{cx - 9:.0f}" y="{base - 34}" width="18" height="34" fill="{door}"/>')


def palm(x, h, base=322, s=1.0):
    t = base - h
    fr = [(-46, 6), (-38, -20), (-12, -34), (18, -34), (42, -18), (48, 8)]
    leaves = "".join(f"M{x} {t}Q{x + dx * s * .55:.0f} {t + dy * s - 14 * s:.0f} {x + dx * s:.0f} {t + dy * s + 8 * s:.0f}Q{x + dx * s * .5:.0f} {t + dy * s * .55 + 2:.0f} {x} {t}Z" for dx, dy in fr)
    return f'<path d="M{x - 3} {base}Q{x + 7} {base - h / 2:.0f} {x - 2} {t}L{x + 3} {t}Q{x + 13} {base - h / 2:.0f} {x + 5} {base}Z" fill="#0b2545"/><path d="{leaves}" fill="#0c8f74"/>'


def scene():
    rings = "".join(f'<circle cx="470" cy="300" r="{r}" fill="{c}"/>' for r, c in ((520, "#0651b8"), (400, "#0c5bc6"), (290, "#1766d2"), (196, "#ff7a59"), (142, "#ff9f4d"), (92, "#ffc531")))
    glint = "".join(f'<rect x="{470 - w / 2}" y="{y}" width="{w}" height="5" rx="2.5" fill="#ffc531"/>' for w, y in ((150, 314), (104, 328), (62, 342)))
    homes = (house(884, 92, 92, "#ffffff", "#ff7a59") + house(1000, 104, 128, "#2bcdaa", "#0b2545") + house(1130, 88, 84, "#ffc531", "#ff7a59", win="pane")
             + house(1242, 108, 112, "#ffffff", "#2bcdaa") + house(1376, 96, 90, "#ff7a59", "#0b2545"))
    return (f'<svg class="scene" viewBox="0 0 1440 360" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false"><g class="rings">{rings}</g>'
            f'<path d="M-20 252Q470 214 960 262" stroke="#f4f8fc" stroke-width="7" fill="none"/>{pylon(300)}{pylon(640)}'
            f'<path d="M0 306H1440V360H0Z" fill="#0b2545"/>{glint}'
            f'<path d="M800 360Q850 318 930 318H1500V360Z" fill="#0d7a63"/>{palm(862, 118)}{homes}{palm(1118, 150)}{palm(1362, 132)}{palm(1428, 170)}</svg>')
