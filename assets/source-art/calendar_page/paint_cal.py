# Paint the zuoya dates onto the calendar's blank page: draw the page flat (seen from the front), then project it onto
# the model's texture through its own surface (each texel -> its 3D point -> where that point is on the flat page).
import json, numpy as np
from PIL import Image, ImageDraw, ImageFont
g = json.load(open('cal_geo.json')); P = np.array(g['P']); U = np.array(g['U']); I = np.array(g['I']).reshape(-1, 3)
TS = 2048
tex = Image.open('cal_base.png').convert('RGB').resize((TS, TS), Image.LANCZOS)
T = np.asarray(tex).astype(np.float32)

nrm = np.array([0, 0.403, 0.915]); nrm /= np.linalg.norm(nrm)
right = np.array([1.0, 0, 0]); up = np.cross(nrm, right); up /= np.linalg.norm(up)
if up[1] < 0: up = -up
X0, X1, Y0, Y1, S = -0.15, 0.15, -0.05, 0.30, 5000          # page picture: metres -> pixels
PW, PH = int((X1 - X0) * S), int((Y1 - Y0) * S)
def px(x, y): return ((x - X0) * S, (Y1 - y) * S)
def w2(v): return (v[..., 0] - X0) * S, (Y1 - v[..., 1]) * S

# ---- the page picture (preview units: 600 px = 0.3 m wide, 0.35 m tall, as in cal_front.png) ----
pv = lambda x, y: px(x / 600 * 0.3 - 0.15, (600 - y) / 600 * 0.35 - 0.05)
page = Image.new('RGBA', (PW, PH), (0, 0, 0, 0)); d = ImageDraw.Draw(page)
ZH = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'; EN = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
f = lambda path, size, idx=0: ImageFont.truetype(path, size, index=idx)
RED, WOOD, CREAM, GOLD = (178, 58, 39, 255), (107, 74, 50, 255), (255, 244, 220, 255), (201, 149, 46, 255)
def text(cx, cy, s, font, fill): d.text((cx, cy), s, font=font, fill=fill, anchor='mm')
# header band (red): 農曆 · LUNAR CALENDAR
hx0, hy0 = pv(88, 48); hx1, hy1 = pv(512, 132)
text((hx0 + hx1) / 2, (hy0 + hy1) / 2 - 22, '農 曆', f(ZH, 130, 3), CREAM)
text((hx0 + hx1) / 2, (hy0 + hy1) / 2 + 62, 'LUNAR CALENDAR', f(EN, 44), (245, 227, 179, 255))
# inside the red frame
bx0, by0 = pv(118, 152); bx1, by1 = pv(487, 465)
cx = (bx0 + bx1) / 2; bw = bx1 - bx0; bh = by1 - by0
text(cx, by0 + bh * 0.13, '每月  ·  EVERY MONTH', f(ZH, 64, 3), WOOD)
text(cx, by0 + bh * 0.13, '', f(EN, 40), WOOD)
for k, (zh, en) in enumerate([('初二', '2nd'), ('十六', '16th')]):
    x = bx0 + bw * (0.27 if k == 0 else 0.73)
    text(x, by0 + bh * 0.47, zh, f(ZH, 175, 3), RED)
    text(x, by0 + bh * 0.72, en, f(EN, 78), RED)
text(cx, by0 + bh * 0.47, '·', f(ZH, 120, 3), GOLD)
# a small seal: 牙 + Zuoya
sy = by0 + bh * 0.9
d.rounded_rectangle((cx - 210, sy - 46, cx - 120, sy + 44), 12, fill=RED)
text(cx - 165, sy - 2, '牙', f(ZH, 70, 3), CREAM)
text(cx + 60, sy - 2, '做牙  Zuoya', f(ZH, 62, 3), WOOD)
page.save('cal_page.png')
PA = np.asarray(page).astype(np.float32)

# ---- the front-most surface (depth buffer in page pixels) ----
a, b, c = P[I[:, 0]], P[I[:, 1]], P[I[:, 2]]
n = np.cross(b - a, c - a); n /= np.maximum(np.linalg.norm(n, axis=1)[:, None], 1e-12)
front = np.where(n @ nrm > 0.5)[0]
proj = np.stack([P @ right, P @ up], 1); depth = P @ nrm
Z = np.full((PH // 4 + 1, PW // 4 + 1), -1e9, np.float32)      # coarse z-buffer (4 px cells)
for t in front:
    q = proj[I[t]]; qx, qy = w2(q); qx /= 4; qy /= 4
    x0, x1 = int(max(0, np.floor(qx.min()))), int(min(Z.shape[1] - 1, np.ceil(qx.max())))
    y0, y1 = int(max(0, np.floor(qy.min()))), int(min(Z.shape[0] - 1, np.ceil(qy.max())))
    Z[y0:y1 + 1, x0:x1 + 1] = np.maximum(Z[y0:y1 + 1, x0:x1 + 1], depth[I[t]].min())

# ---- paint: rasterise each front triangle in texture space ----
out = T.copy(); painted = 0
for t in front:
    uv = U[I[t]] * TS - 0.5
    x0, x1 = int(np.floor(uv[:, 0].min())) - 1, int(np.ceil(uv[:, 0].max())) + 1
    y0, y1 = int(np.floor(uv[:, 1].min())) - 1, int(np.ceil(uv[:, 1].max())) + 1
    x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, TS - 1), min(y1, TS - 1)
    if x1 < x0 or y1 < y0: continue
    gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
    (ax, ay), (bx, by), (cx_, cy_) = uv
    den = (by - cy_) * (ax - cx_) + (cx_ - bx) * (ay - cy_)
    if abs(den) < 1e-12: continue
    l1 = ((by - cy_) * (gx - cx_) + (cx_ - bx) * (gy - cy_)) / den
    l2 = ((cy_ - ay) * (gx - cx_) + (ax - cx_) * (gy - cy_)) / den
    l3 = 1 - l1 - l2
    m = (l1 > -0.03) & (l2 > -0.03) & (l3 > -0.03)
    if not m.any(): continue
    W3 = np.stack([l1[m], l2[m], l3[m]], 1)
    p3 = W3 @ P[I[t]]
    qx, qy = w2(np.stack([p3 @ right, p3 @ up], 1))
    dz = p3 @ nrm
    ix, iy = np.clip(qx.astype(int), 0, PW - 1), np.clip(qy.astype(int), 0, PH - 1)
    zf = Z[np.clip(iy // 4, 0, Z.shape[0] - 1), np.clip(ix // 4, 0, Z.shape[1] - 1)]
    vis = dz > zf - 0.006                                          # (only the page you see, not the ones behind it)
    col = PA[iy, ix]; al = col[:, 3:4] / 255 * vis[:, None]
    ty, tx = gy[m], gx[m]
    out[ty, tx] = out[ty, tx] * (1 - al) + col[:, :3] * al
    painted += int((al[:, 0] > 0).sum())
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save('cal_base_dated.png')
print('texels painted', painted)
