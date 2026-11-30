# (used to build assets/source-art/sprite_shrine.svg: python3 stone_lion.py writes a preview; the shrine SVG embeds lion(...))
# A cartoon Taiwanese temple stone lion (石獅) for the P01 shrine sprite, facing +x, sitting on its plinth (y = 0 is the ground).
# kind: 'ball' (a carved ball under the front paw) or 'cub' (a little cub under the paw).
import math

DEFS = '''<linearGradient id="lnStone" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ECE6DA"/><stop offset=".55" stop-color="#CFC7B8"/><stop offset="1" stop-color="#A79D8D"/></linearGradient>
<linearGradient id="lnStoneD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9C0B0"/><stop offset="1" stop-color="#958A79"/></linearGradient>
<linearGradient id="lnBase" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D9D1C2"/><stop offset="1" stop-color="#A89E8E"/></linearGradient>
<radialGradient id="lnFace" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#F2EDE3"/><stop offset=".7" stop-color="#D2CABB"/><stop offset="1" stop-color="#B0A696"/></radialGradient>'''

LINE = '#7E7466'


def curl(cx, cy, r, turn=1):
    """a mane curl: a small round lump with a spiral carved in it"""
    pts = []
    for k in range(0, 15):
        a = turn * k * 0.55
        rr = r * 0.82 * (1 - k / 17)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d = 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in pts)
    return (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="url(#lnStone)" stroke="{LINE}" stroke-width=".55"/>'
            f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width=".55" opacity=".85"/>')


def lion(kind='ball'):
    s = []
    # plinth: a carved base with a slab on top
    s.append(f'<rect x="-18" y="-9" width="36" height="9" rx="1" fill="url(#lnBase)" stroke="{LINE}" stroke-width=".8"/>')
    s.append(f'<rect x="-15.5" y="-7" width="31" height="5" rx=".6" fill="none" stroke="{LINE}" stroke-width=".5" opacity=".7"/>')
    s.append(f'<rect x="-16" y="-12.5" width="32" height="3.8" rx="1" fill="url(#lnStone)" stroke="{LINE}" stroke-width=".7"/>')
    # tail: a flame of curls rising behind the back
    s.append(f'<path d="M-10 -20 C-19 -22 -21 -32 -17 -38 C-14 -42 -9 -41 -10 -36 C-13 -35 -14 -31 -11 -29 Z" fill="url(#lnStoneD)" stroke="{LINE}" stroke-width=".7"/>')
    s += [curl(-16.5, -38.5, 3.3, 1), curl(-19, -31.5, 2.8, -1), curl(-13, -43.5, 2.6, 1)]
    # haunch and body (sitting upright)
    s.append(f'<ellipse cx="-6.5" cy="-18" rx="10.5" ry="8.5" fill="url(#lnStoneD)" stroke="{LINE}" stroke-width=".8"/>')
    s.append(f'<path d="M-11 -13 C-13 -27 -6 -38 4 -38 C12 -38 16 -28 14 -13 Z" fill="url(#lnStone)" stroke="{LINE}" stroke-width=".8"/>')
    s.append('<path d="M-6 -30 C-7 -24 -7 -19 -5 -14" fill="none" stroke="#FFFFFF" stroke-width="2.2" opacity=".28" stroke-linecap="round"/>')
    # back paw
    s.append(f'<ellipse cx="-11" cy="-13.4" rx="4.6" ry="2.2" fill="url(#lnStone)" stroke="{LINE}" stroke-width=".7"/>')
    # front legs, straight, with toes
    for x0 in (2.5, 8.5):
        s.append(f'<path d="M{x0} -27 L{x0 + 5} -27 L{x0 + 5.4} -14 L{x0 - .4} -14 Z" fill="url(#lnStone)" stroke="{LINE}" stroke-width=".7"/>')
    if kind == 'ball':
        # the carved ball (繡球) under the right front paw
        s.append(f'<circle cx="14.6" cy="-17.6" r="5" fill="url(#lnFace)" stroke="{LINE}" stroke-width=".8"/>')
        s.append(f'<path d="M10 -17.6 Q14.6 -14 19.2 -17.6 M14.6 -22.6 Q11.4 -17.6 14.6 -12.6 M11.2 -20.8 L18 -14.4 M18 -20.8 L11.2 -14.4" fill="none" stroke="{LINE}" stroke-width=".5"/>')
        s.append(f'<path d="M10.6 -22.5 q2.6 -2.2 6.6 -.6 l.4 3 l-7.4 .2 Z" fill="url(#lnStone)" stroke="{LINE}" stroke-width=".7"/>')   # paw on top
    else:
        # a little cub under the paw, looking up at its mother
        s.append(f'<ellipse cx="15" cy="-15.2" rx="4.4" ry="2.6" fill="url(#lnStoneD)" stroke="{LINE}" stroke-width=".7"/>')
        s.append(f'<circle cx="16.6" cy="-19" r="3.2" fill="url(#lnFace)" stroke="{LINE}" stroke-width=".7"/>')
        s.append('<circle cx="17.6" cy="-19.6" r=".7" fill="#3A2A1E"/><path d="M16.8 -17.6 q1 .6 2 0" stroke="#3A2A1E" stroke-width=".5" fill="none"/>')
        s += [curl(14.4, -21.4, 1.5, 1)]
        s.append(f'<path d="M10.6 -24 q3 -1.4 6 .4 l-.6 2.2 l-5.6 0 Z" fill="url(#lnStone)" stroke="{LINE}" stroke-width=".7"/>')
    for x0 in (2.2, 8.2):
        for k in range(3):
            s.append(f'<path d="M{x0 + .6 + k * 1.7} -14 q.85 -1.4 1.7 0" fill="none" stroke="{LINE}" stroke-width=".45"/>')
    # red sash with a gold bell (as on Taiwanese temple lions)
    s.append('<path d="M-6 -33 Q4 -27.5 14.5 -33.2" fill="none" stroke="#B23A27" stroke-width="3" stroke-linecap="round"/>')
    s.append('<path d="M-6 -33 Q4 -27.5 14.5 -33.2" fill="none" stroke="#E07A5F" stroke-width=".9" stroke-linecap="round" opacity=".7"/>')
    s.append('<circle cx="5" cy="-28.4" r="2.4" fill="#E2B655" stroke="#8A6416" stroke-width=".6"/><path d="M3.6 -28 h2.8" stroke="#8A6416" stroke-width=".5"/>')
    # mane: a crown of curls round the back and top of the head, and a curly beard under the jaw
    for a in range(115, 300, 22):
        r = math.radians(a)
        s.append(curl(4 + 14.6 * math.cos(r), -47 + 14.6 * math.sin(r), 3.6, 1 if a % 44 else -1))
    for (x, y) in ((6, -34.4), (10.4, -35.6), (14, -37.6)):
        s.append(curl(x, y, 2.4, 1))
    # the big head
    s.append(f'<circle cx="5.5" cy="-47" r="12.6" fill="url(#lnFace)" stroke="{LINE}" stroke-width=".9"/>')
    # ear
    s.append(f'<path d="M-2.5 -57 q-3 -5 2 -6.4 q3 2.6 1.6 6.2 Z" fill="url(#lnStoneD)" stroke="{LINE}" stroke-width=".6"/>')
    # brows (heavy, curling)
    s.append(f'<path d="M4.4 -53.5 q4 -4.2 8.6 -1.6 q3 1.6 4.6 -.6" fill="none" stroke="{LINE}" stroke-width="1.3" stroke-linecap="round"/>')
    # bulging eyes (3/4 view: the near one bigger)
    s.append(f'<circle cx="9.2" cy="-49.6" r="3.3" fill="#F6F2EA" stroke="{LINE}" stroke-width=".7"/><circle cx="10.2" cy="-49.4" r="1.6" fill="#3A2A1E"/><circle cx="10.7" cy="-50.1" r=".55" fill="#FFFFFF"/>')
    s.append(f'<circle cx="15.6" cy="-49.2" r="2.3" fill="#F6F2EA" stroke="{LINE}" stroke-width=".6"/><circle cx="16.3" cy="-49" r="1.1" fill="#3A2A1E"/>')
    # broad nose
    s.append(f'<ellipse cx="17.4" cy="-44.4" rx="3" ry="2.4" fill="url(#lnStone)" stroke="{LINE}" stroke-width=".7"/><circle cx="18.6" cy="-44" r=".7" fill="{LINE}"/>')
    # wide open grin with teeth and a red tongue
    s.append(f'<path d="M7.6 -40.6 Q13.4 -34.6 19.6 -40.2 Q14 -38.6 7.6 -40.6 Z" fill="#7E2418" stroke="{LINE}" stroke-width=".7"/>')
    s.append('<path d="M11 -38.4 q2.4 1.6 4.8 0" fill="#D2593F"/>')
    s.append('<path d="M9.2 -40.2 l1 1.6 l1 -1.4 M15.6 -39.8 l.9 1.5 l1 -1.6" fill="#FBF7EE" stroke="#FBF7EE" stroke-width=".4"/>')
    # cheek curl and a soft highlight on the forehead
    s.append(curl(1.4, -42.6, 2.8, -1))
    s.append('<ellipse cx="6" cy="-52.5" rx="4.5" ry="2.2" fill="#FFFFFF" opacity=".3"/>')
    return ''.join(s)


if __name__ == '__main__':
    W = 300
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-30 -70 120 80" width="{W * 3}" height="{W * 2}"><defs>{DEFS}</defs>'
           f'<rect x="-30" y="-70" width="120" height="80" fill="#9DBF86"/>'
           f'<g transform="translate(0 0)">{lion("cub")}</g><g transform="translate(60 0) scale(-1 1)">{lion("ball")}</g></svg>')
    open('lion_preview.svg', 'w').write(svg)
