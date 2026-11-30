# Zuoya calendar page (P09)

The team's lunar calendar model (`assets/models/p09/calendar.glb`) had a blank page, so "View in AR" for Zuoya
showed an empty calendar. These scripts paint the zuoya dates (農曆 · 每月 初二 · 十六 / 2nd · 16th · 做牙 Zuoya)
onto the model's own texture, following the curve of the page.

1. `node dumptex.mjs calendar.glb cal_base.webp` then convert it to `cal_base.png` (any image tool)
2. `node geo.mjs calendar.glb cal_geo.json` (positions, UVs, triangles)
3. `python3 paint_cal.py` → `cal_base_dated.png` (2048 × 2048); save it as WebP (`cal_base_dated.webp`)
4. `node settex.mjs calendar.glb cal_base_dated.webp calendar_dated.glb`

The Node scripts need `@gltf-transform/core`, `@gltf-transform/extensions` and `meshoptimizer`. The P09 story
picture `assets/img/p09_calendar.webp` is rendered from the dated model with `assets/source-art/render/render.py`
(scene `p09.calendar`, 450 × 548, camera at [-0.23, 0.3, 0.78] looking at [0, 0.14, 0], fov 28, studio lights).
