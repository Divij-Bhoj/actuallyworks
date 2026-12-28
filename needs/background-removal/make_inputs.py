"""Places ten scanned objects in real places, so the exact outline of each object is known.

Objects: Google Scanned Objects (CC BY 4.0), scans of real things. Places: Poly Haven panoramas (CC0). A small renderer below draws
each object with light, a soft shadow and slight camera blur, and keeps the object's true coverage as the answer."""
import io, json, os, pathlib, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageFilter
here = pathlib.Path(__file__).parent; out = here / "inputs"; out.mkdir(exist_ok=True); cache = pathlib.Path(os.environ.get("AW_CACHE", "/tmp/aw-cache")); cache.mkdir(exist_ok=True, parents=True)
W, H = 960, 720
#        name        object                                                     place                 turn  tilt  size  look direction, up-down
SCENES = [("horse", "Breyer_Horse_Of_The_Year_2015", "greenwich_park_02", 60, 8, .74, 40, -14), ("lamp", "3D_Dollhouse_Lamp", "comfy_cafe", 20, 10, .72, 200, -18),
          ("headset", "HyperX_Cloud_II_Headset_Red", "artist_workshop", 35, 18, .66, 120, -25), ("teapot", "Threshold_Porcelain_Teapot_White", "garden_nook", 25, 16, .62, 300, -22),
          ("boot", "Womens_Hikerfish_Boot_in_Black_Leopard_ridcCWsv8rW", "cobblestone_street_night", 70, 12, .6, 80, -20), ("lion", "Schleich_Lion_Action_Figure", "ivy_beach_overcast", 50, 8, .7, 10, -12),
          ("basket", "Spritz_Easter_Basket_Plastic_Teal", "lythwood_terrace", 30, 20, .66, 150, -24), ("scissors", "Diamond_Visions_Scissors_Red", "aft_lounge", 15, 62, .7, 250, -35),
          ("backpack", "Jansport_School_Backpack_Blue_Streak", "german_town_street", 20, 8, .74, 330, -10), ("mug", "Room_Essentials_Mug_White_Yellow", "birbeck_street_underpass", 50, 18, .52, 60, -22)]


def get(url, name):
    p = cache / name
    if not p.exists(): p.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "actuallyworks"}), timeout=180).read())
    return p.read_bytes()


def model(n):
    u = f"https://fuel.gazebosim.org/1.0/GoogleResearch/models/{n}/1/files/"; v, vt, f, ft = [], [], [], []
    for l in get(u + "meshes/model.obj", n + ".obj").decode().splitlines():
        p = l.split()
        if not p: continue
        if p[0] == "v": v.append([float(x) for x in p[1:4]])
        elif p[0] == "vt": vt.append([float(x) for x in p[1:3]])
        elif p[0] == "f":
            c = [q.split("/") for q in p[1:]]
            for i in range(1, len(c) - 1): f.append([int(c[k][0]) - 1 for k in (0, i, i + 1)]); ft.append([int(c[k][1]) - 1 for k in (0, i, i + 1)])
    return np.array(v), np.array(vt), np.array(f), np.array(ft), np.asarray(Image.open(io.BytesIO(get(u + "materials/textures/texture.png", n + ".png"))).convert("RGB"), float)


def place(n, yaw, pitch):   # an ordinary camera view cut out of the panorama
    pano = Image.open(io.BytesIO(get(f"https://dl.polyhaven.org/file/ph-assets/HDRIs/extra/Tonemapped%20JPG/{n}.jpg", n + ".jpg"))).convert("RGB"); pano = np.asarray(pano.resize((4096, 2048), Image.LANCZOS), float)
    y, x = np.mgrid[0:H, 0:W]; d = np.stack([(x - W / 2) / (W * .8), -(y - H / 2) / (W * .8), np.ones_like(x, float)], -1); d /= np.linalg.norm(d, axis=-1, keepdims=True); a, b = np.radians(yaw), np.radians(pitch)
    Y = d[..., 1] * np.cos(b) + d[..., 2] * np.sin(b); Z = -d[..., 1] * np.sin(b) + d[..., 2] * np.cos(b); lon = np.arctan2(d[..., 0], Z) + a; lat = np.arcsin(np.clip(Y, -1, 1))
    u = (lon / (2 * np.pi) % 1) * 4095; w = np.clip((0.5 - lat / np.pi) * 2047, 0, 2046); u0, w0 = u.astype(int), w.astype(int); fu, fw = (u - u0)[..., None], (w - w0)[..., None]; u1 = (u0 + 1) % 4096
    return (pano[w0, u0] * (1 - fu) + pano[w0, u1] * fu) * (1 - fw) + (pano[w0 + 1, u0] * (1 - fu) + pano[w0 + 1, u1] * fu) * fw


def draw(n, turn, tilt, size, S=3):   # a plain z-buffer renderer at three times the size, shrunk afterwards so edges are smooth
    v, vt, f, ft, tex = model(n); w, h = W * S, H * S; v = v - (v.max(0) + v.min(0)) / 2; a, b = np.radians(turn), np.radians(tilt)
    v = v @ np.array([[np.cos(a), np.sin(a), 0], [-np.sin(a), np.cos(a), 0], [0, 0, 1]]); X, D, U = v[:, 0], v[:, 1] * np.cos(b) - v[:, 2] * np.sin(b), v[:, 2] * np.cos(b) + v[:, 1] * np.sin(b)
    r = max(np.ptp(X), np.ptp(U) * W / H * .95); dist = r * 3.2; k = size * w / r * dist / (dist + D); px, py = w / 2 + X * k, h * .54 - U * k
    P = np.stack([X, D, U], 1); nrm = np.cross(P[f[:, 1]] - P[f[:, 0]], P[f[:, 2]] - P[f[:, 0]]); nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-12; light = np.array([-.45, -.65, .62]); shade = .42 + .62 * np.clip(np.abs(nrm @ (light / np.linalg.norm(light))), 0, 1)
    zb = np.full((h, w), np.inf); rgb = np.zeros((h, w, 3), np.float32); th, tw = tex.shape[:2]
    for i, (q, t) in enumerate(zip(f, ft)):
        x, y, z = px[q], py[q], D[q]; x0, x1, y0, y1 = max(int(x.min()), 0), min(int(x.max()) + 2, w), max(int(y.min()), 0), min(int(y.max()) + 2, h); den = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
        if x1 <= x0 or y1 <= y0 or abs(den) < 1e-9: continue
        gy, gx = np.mgrid[y0:y1, x0:x1]; l0 = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / den; l1 = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / den; l2 = 1 - l0 - l1
        zz = l0 * z[0] + l1 * z[1] + l2 * z[2]; m = (l0 >= -1e-6) & (l1 >= -1e-6) & (l2 >= -1e-6) & (zz < zb[y0:y1, x0:x1])
        if not m.any(): continue
        uv = l0[m][:, None] * vt[t[0]] + l1[m][:, None] * vt[t[1]] + l2[m][:, None] * vt[t[2]]
        zb[y0:y1, x0:x1][m] = zz[m]; rgb[y0:y1, x0:x1][m] = tex[np.clip(((1 - uv[:, 1]) * th).astype(int), 0, th - 1), np.clip((uv[:, 0] * tw).astype(int), 0, tw - 1)] * shade[i]
    cov = np.isfinite(zb).astype(np.float32); s = lambda z: z.reshape(H, S, W, S, *z.shape[2:]).mean((1, 3)); al = s(cov); return s(rgb) / np.maximum(al, 1e-6)[..., None], al


def scene(s):
    name, obj, where, turn, tilt, size, yaw, pitch = s; col, al = draw(obj, turn, tilt, size); bg = place(where, yaw, pitch); lum = bg[H // 2:].mean((0, 1)); col = col * (0.55 + 0.45 * lum / 128)
    ys, xs = np.nonzero(al > .5); foot = np.zeros((H, W)); y1 = ys.max(); yy, xx = np.mgrid[0:H, 0:W]; cx, rx = (xs.min() + xs.max()) / 2, np.ptp(xs) / 2 * .95
    foot = np.exp(-(((xx - cx) / rx) ** 2 + ((yy - y1 + 8) / (rx * .22 + 6)) ** 2) ** 1.4); bg = bg * (1 - .5 * foot[..., None]); bg = np.asarray(Image.fromarray(np.clip(bg, 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.1)), float)
    im = np.clip(bg * (1 - al[..., None]) + col * al[..., None], 0, 255); im = Image.fromarray(im.astype("uint8")).filter(ImageFilter.GaussianBlur(.45)); im = np.asarray(im, float) + np.random.default_rng(len(name)).normal(0, 2, (H, W, 1))
    Image.fromarray(np.clip(im, 0, 255).astype("uint8")).save(out / f"{name}.jpg", quality=84); (out / "truth").mkdir(exist_ok=True); Image.fromarray((al * 255).round().astype("uint8")).save(out / "truth" / f"{name}.png", optimize=True)


if __name__ == "__main__":
    from multiprocessing import Pool
    with ThreadPoolExecutor(8) as t: list(t.map(lambda s: model(s[1]), SCENES)); list(t.map(lambda s: get(f"https://dl.polyhaven.org/file/ph-assets/HDRIs/extra/Tonemapped%20JPG/{s[2]}.jpg", s[2] + ".jpg"), SCENES))
    with Pool(4) as p: p.map(scene, SCENES)
    (out / "sources.json").write_text(json.dumps([{"image": s[0], "object": f"https://fuel.gazebosim.org/1.0/GoogleResearch/models/{s[1]}", "place": f"https://polyhaven.com/a/{s[2]}"} for s in SCENES], indent=1))
