"""Petits générateurs de schémas SVG pour les chapitres de physique-chimie."""

FONT = 'font-family="Lexend,sans-serif"'


def svg(w, h, body, label, maxw=None):
    mw = maxw or w
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" '
            f'style="width:100%;max-width:{mw}px;display:block;margin:10px auto" {FONT}>{body}</svg>')


def ccm(cols, label="Chromatogramme"):
    """cols : liste de (nom, [hauteurs des taches entre 0 et 1])."""
    n = len(cols)
    W, H = 70 * n + 60, 300
    x0, y_dep, y_front = 30, 255, 45
    b = (f'<rect x="{x0}" y="20" width="{W-2*x0}" height="260" rx="6" fill="var(--card)" stroke="var(--ink)" stroke-width="2"/>'
         f'<line x1="{x0}" x2="{W-x0}" y1="{y_dep}" y2="{y_dep}" stroke="var(--mut)" stroke-dasharray="5 4"/>'
         f'<line x1="{x0}" x2="{W-x0}" y1="{y_front}" y2="{y_front}" stroke="var(--blue)" stroke-width="1.5" stroke-dasharray="2 4"/>'
         f'<text x="{W-x0-4}" y="{y_front-6}" text-anchor="end" font-size="12" fill="var(--blue)">front du solvant</text>'
         f'<text x="{W-x0-4}" y="{y_dep+16}" text-anchor="end" font-size="12" fill="var(--mut)">ligne de dépôt</text>')
    for i, (name, spots) in enumerate(cols):
        cx = x0 + 35 + 70 * i
        b += f'<circle cx="{cx}" cy="{y_dep}" r="3" fill="var(--mut)"/>'
        for h in spots:
            cy = y_dep - h * (y_dep - y_front)
            b += f'<ellipse cx="{cx}" cy="{cy:.0f}" rx="11" ry="7" fill="var(--amber)" opacity=".85"/>'
        b += f'<text x="{cx}" y="296" text-anchor="middle" font-size="16" font-weight="600" fill="var(--ink)">{name}</text>'
    return svg(W, 300, b, label, maxw=W + 40)


# ---------- circuits électriques ----------
def _wire(pts):
    return '<polyline points="' + " ".join(f"{x},{y}" for x, y in pts) + '" fill="none" stroke="var(--ink)" stroke-width="2"/>'


def _lab(x, y, t, size=15, anchor="middle", color="var(--ink)", w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{color}" paint-order="stroke" stroke="var(--card)" stroke-width="4">{t}</text>'


def comp(kind, x, y, vert=False, label="", lpos=None):
    """Composant centré en (x,y), sur un fil horizontal (ou vertical si vert=True). Longueur occupée : 40."""
    g = ""
    if kind == "R":
        g = '<rect x="-20" y="-8" width="40" height="16" fill="var(--card)" stroke="var(--ink)" stroke-width="2"/>'
    elif kind == "CTN":
        g = ('<rect x="-20" y="-8" width="40" height="16" fill="var(--card)" stroke="var(--ink)" stroke-width="2"/>'
             '<path d="M-18,14 L-8,14 L18,-14" fill="none" stroke="var(--ink)" stroke-width="1.6"/>'
             '<text x="12" y="16" font-size="11" fill="var(--ink)">θ</text>')
    elif kind == "LDR":
        g = ('<rect x="-20" y="-8" width="40" height="16" fill="var(--card)" stroke="var(--ink)" stroke-width="2"/>'
             '<path d="M-14,-24 L-4,-12 M-6,-24 L4,-12" stroke="var(--amber)" stroke-width="2"/>'
             '<path d="M-4,-12 l-6,-1 M-4,-12 l-1,-6 M4,-12 l-6,-1 M4,-12 l-1,-6" stroke="var(--amber)" stroke-width="2"/>')
    elif kind == "L":
        g = ('<circle r="14" fill="var(--card)" stroke="var(--ink)" stroke-width="2"/>'
             '<path d="M-10,-10 L10,10 M-10,10 L10,-10" stroke="var(--ink)" stroke-width="2"/>'
             '<line x1="-20" x2="-14" y1="0" y2="0" stroke="var(--ink)" stroke-width="2"/><line x1="14" x2="20" y1="0" y2="0" stroke="var(--ink)" stroke-width="2"/>')
    elif kind in ("A", "V"):
        g = (f'<circle r="15" fill="var(--card)" stroke="var(--ink)" stroke-width="2"/>'
             f'<text y="6" text-anchor="middle" font-size="17" font-weight="700" fill="var(--ink)">{kind}</text>'
             '<line x1="-20" x2="-15" y1="0" y2="0" stroke="var(--ink)" stroke-width="2"/><line x1="15" x2="20" y1="0" y2="0" stroke="var(--ink)" stroke-width="2"/>')
    elif kind == "G":  # pile / générateur : grand trait (+) et petit trait épais (-)
        g = ('<rect x="-6" y="-24" width="12" height="48" fill="var(--card)"/>'
             '<line x1="-5" x2="-5" y1="-20" y2="20" stroke="var(--ink)" stroke-width="2"/>'
             '<line x1="5" x2="5" y1="-10" y2="10" stroke="var(--ink)" stroke-width="5"/>'
             '<text x="-14" y="-12" text-anchor="middle" font-size="14" font-weight="700" fill="var(--red)">+</text>'
             '<line x1="-20" x2="-5" y1="0" y2="0" stroke="var(--ink)" stroke-width="2"/><line x1="5" x2="20" y1="0" y2="0" stroke="var(--ink)" stroke-width="2"/>')
    elif kind == "K":  # interrupteur fermé
        g = ('<rect x="-16" y="-14" width="32" height="18" fill="var(--card)"/>'
             '<circle cx="-14" r="2.5" fill="var(--ink)"/><circle cx="14" r="2.5" fill="var(--ink)"/>'
             '<line x1="-14" y1="0" x2="14" y2="0" stroke="var(--ink)" stroke-width="2"/>'
             '<line x1="-20" x2="-14" y1="0" y2="0" stroke="var(--ink)" stroke-width="2"/><line x1="14" x2="20" y1="0" y2="0" stroke="var(--ink)" stroke-width="2"/>')
    rot = ' rotate(90)' if vert else ''
    out = f'<g transform="translate({x},{y}){rot}">{g}</g>'
    if label:
        lx, ly = lpos if lpos else ((x + 30, y + 5) if vert else (x, y - 22))
        out += _lab(lx, ly, label, anchor="start" if vert and not lpos else "middle")
    return out


def node(x, y, name=""):
    s = f'<circle cx="{x}" cy="{y}" r="4" fill="var(--ink)"/>'
    if name:
        s += _lab(x - 10, y - 8, name, 14, "end")
    return s


def arrow_i(x, y, label, direction="r"):
    """Flèche d'intensité posée sur un fil."""
    d = {"r": "M-7,-6 L5,0 L-7,6", "l": "M7,-6 L-5,0 L7,6", "d": "M-6,-7 L0,5 L6,-7", "u": "M-6,7 L0,-5 L6,7"}[direction]
    s = f'<path transform="translate({x},{y})" d="{d}" fill="none" stroke="var(--red)" stroke-width="2.4"/>'
    if direction in "rl":
        s += _lab(x, y - 10, label, 14, color="var(--red)")
    else:
        s += _lab(x + 12, y + 5, label, 14, "start", color="var(--red)")
    return s


def arrow_u(x1, y1, x2, y2, label, off=26):
    """Flèche de tension (de x1,y1 vers x2,y2), décalée parallèlement au dipôle."""
    import math
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L * off, dx / L * off
    ax1, ay1, ax2, ay2 = x1 + nx, y1 + ny, x2 + nx, y2 + ny
    ang = math.atan2(ay2 - ay1, ax2 - ax1)
    hx1 = ax2 - 10 * math.cos(ang - 0.4); hy1 = ay2 - 10 * math.sin(ang - 0.4)
    hx2 = ax2 - 10 * math.cos(ang + 0.4); hy2 = ay2 - 10 * math.sin(ang + 0.4)
    s = (f'<line x1="{ax1:.0f}" y1="{ay1:.0f}" x2="{ax2:.0f}" y2="{ay2:.0f}" stroke="var(--blue)" stroke-width="2.2"/>'
         f'<path d="M{hx1:.0f},{hy1:.0f} L{ax2:.0f},{ay2:.0f} L{hx2:.0f},{hy2:.0f}" fill="none" stroke="var(--blue)" stroke-width="2.2"/>')
    s += _lab((ax1 + ax2) / 2 + nx * 0.6, (ay1 + ay2) / 2 + ny * 0.6 + 5, label, 15, color="var(--blue)")
    return s


def circuit(w, h, parts, label, maxw=None):
    return svg(w, h, "".join(parts), label, maxw)


wire = _wire
lab = _lab


# ---------- schémas de Lewis ----------
def lewis(w, h, atoms, bonds=(), pairs=(), label="Schéma de Lewis", maxw=None):
    """atoms : [(x, y, 'O')] ; bonds : [(i, j, ordre)] ; pairs : [(i, angle en degrés)] (0 = droite, 90 = haut)."""
    import math
    b = ""
    for i, j, o in bonds:
        x1, y1, _ = atoms[i]; x2, y2, _ = atoms[j]
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        nx, ny = -uy, ux
        offs = {1: [0], 2: [-4, 4], 3: [-6, 0, 6]}[o]
        for k in offs:
            b += (f'<line x1="{x1+ux*16+nx*k:.1f}" y1="{y1+uy*16+ny*k:.1f}" x2="{x2-ux*16+nx*k:.1f}" y2="{y2-uy*16+ny*k:.1f}" '
                  'stroke="var(--ink)" stroke-width="2.4" stroke-linecap="round"/>')
    for i, ang in pairs:
        x, y, _ = atoms[i]; a = math.radians(ang)
        cx, cy = x + 21 * math.cos(a), y - 21 * math.sin(a)
        tx, ty = -math.sin(a) * 8, -math.cos(a) * 8
        b += (f'<line x1="{cx-tx:.1f}" y1="{cy-ty:.1f}" x2="{cx+tx:.1f}" y2="{cy+ty:.1f}" stroke="var(--red)" '
              'stroke-width="2.6" stroke-linecap="round"/>')
    for x, y, t in atoms:
        b += f'<text x="{x}" y="{y+7}" text-anchor="middle" font-size="22" font-weight="700" fill="var(--ink)">{t}</text>'
    return svg(w, h, b, label, maxw)


def vec(x, y, letter, color, size=17, rest="", anchor="start"):
    """Nom de vecteur (lettre surmontée d'une flèche dessinée) + texte facultatif.
    Pour anchor="end", la flèche est calée sur la première lettre en estimant la largeur du texte."""
    w = 0.66 * size
    if anchor == "end":
        tot = w + 0.56 * size * len(rest)
        x0 = x - tot
    else:
        x0 = x
    ya = y - 0.88 * size
    t = (f'<text x="{x0:.1f}" y="{y}" font-size="{size}" font-weight="700" fill="{color}" '
         f'paint-order="stroke" stroke="var(--card)" stroke-width="4">{letter}'
         + (f'<tspan font-weight="600">{rest}</tspan>' if rest else '') + '</text>')
    a = (f'<path d="M{x0+1:.1f},{ya:.1f}H{x0+w-1:.1f}" stroke="{color}" stroke-width="1.6"/>'
         f'<path d="M{x0+w+1.5:.1f},{ya:.1f}l-5,-3v6z" fill="{color}"/>')
    return t + a
