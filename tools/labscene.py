"""Render a lab-like flight room with PyBullet for the About page (Current projects, slide 1).

Modelled on the SAS Lab flight area: dark grey carpet floor, black safety-net walls over a black curtain, black net
poles, and varied everyday obstacles (cardboard boxes, traffic cones, a table, a shelf, a bin, foam blocks, and a
yellow-black ground robot). Writes img/proj_room.webp (wide view) and img/proj_cam.webp (onboard camera view).
Run with the tello_gpu env:  ~/anaconda3/envs/tello_gpu/bin/python -I tools/labscene.py
"""
import math
import os
import tempfile

import numpy as np
import pybullet as p
import pybullet_data
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "img")
TMP = tempfile.mkdtemp()
rng = np.random.default_rng(7)


# ---------------------------------------------------------------- textures
def save(img, name):
    path = os.path.join(TMP, name)
    img.save(path)
    return path


def carpet(n=1024):
    base = np.full((n, n, 3), (74, 76, 80), float)
    base += rng.normal(0, 3, (n, n, 1))                        # fine fibre noise (more grain is added after render)
    blot = np.array(Image.fromarray(rng.normal(0, 1, (32, 32)).astype(np.float32)).resize((n, n), Image.BICUBIC))
    base += blot[..., None] * 5                                 # soft wear patches
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))


def netwall(w=2048, h=1024, curtain=0.22):
    img = Image.new("RGB", (w, h))
    g = np.linspace(214, 186, h)[:, None, None] * np.ones((1, w, 3))
    g[..., 2] += 4
    img = Image.fromarray(g.astype(np.uint8))                   # pale lab wall behind the net
    d = ImageDraw.Draw(img)
    for x in range(0, w, 260):                                  # faint wall panels / pipes behind
        d.rectangle([x + 40, 60, x + 52, h], fill=(170, 172, 176))
    cell = 22
    for x in range(-h, w, cell):                                # diamond net
        d.line([(x, 0), (x + h, h)], fill=(52, 52, 56), width=1)
        d.line([(x + h, 0), (x, h)], fill=(52, 52, 56), width=1)
    for y in range(0, h, 170):                                  # net seams
        d.line([(0, y), (w, y)], fill=(30, 30, 30), width=3)
    return img.filter(ImageFilter.GaussianBlur(0.6))


def cardboard(w=512, h=512, tape=True, label=False):
    c = np.array((176, 134, 88), float)
    a = np.ones((h, w, 3)) * c + rng.normal(0, 6, (h, w, 1))
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    if tape:
        d.rectangle([w // 2 - 28, 0, w // 2 + 28, h], fill=(198, 170, 120))
    if label:
        d.rectangle([60, 300, 220, 400], fill=(236, 234, 226))
        for k in range(4):
            d.line([(75, 320 + k * 20), (200, 320 + k * 20)], fill=(70, 70, 70), width=4)
    d.rectangle([0, 0, w - 1, h - 1], outline=(140, 102, 64), width=6)
    return img


def curtain(w=1024, h=128):
    a = np.full((h, w, 3), 20.0)
    a += (np.sin(np.arange(w) / 5.0) * 7)[None, :, None]          # folds
    a += rng.normal(0, 2, (h, w, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def ceiling(w=1024, h=1024):
    img = Image.new("RGB", (w, h), (58, 60, 64))
    d = ImageDraw.Draw(img)
    for i in range(3):
        for j in range(3):
            x, y = 120 + i * 330, 120 + j * 330
            d.rectangle([x, y, x + 120, y + 220], fill=(250, 250, 244))
    return img


def solid(rgb, n=64):
    return Image.new("RGB", (n, n), rgb)


# ---------------------------------------------------------------- scene
p.connect(p.DIRECT)
p.setAdditionalSearchPath(pybullet_data.getDataPath())


def tex(img, name):
    return p.loadTexture(save(img, name))


def box(pos, half, rgba=(1, 1, 1, 1), texture=None, yaw=0.0):
    v = p.createVisualShape(p.GEOM_BOX, halfExtents=half, rgbaColor=rgba)
    b = p.createMultiBody(0, -1, v, pos, p.getQuaternionFromEuler([0, 0, yaw]))
    if texture is not None:
        p.changeVisualShape(b, -1, textureUniqueId=texture, rgbaColor=[1, 1, 1, 1])
    return b


def cyl(pos, r, hgt, rgba):
    v = p.createVisualShape(p.GEOM_CYLINDER, radius=r, length=hgt, rgbaColor=rgba)
    return p.createMultiBody(0, -1, v, [pos[0], pos[1], pos[2] + hgt / 2])


def cone(pos, r=0.14, hgt=0.46, seg=28):
    """Traffic cone: orange mesh with a white band and a black square base."""
    verts, idx = [[0, 0, hgt]], []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        verts.append([r * math.cos(a), r * math.sin(a), 0])
    for i in range(seg):
        idx += [0, 1 + i, 1 + (i + 1) % seg]
    v = p.createVisualShape(p.GEOM_MESH, vertices=verts, indices=idx, rgbaColor=[1.0, 0.38, 0.06, 1])
    p.createMultiBody(0, -1, v, [pos[0], pos[1], 0.03])
    band = p.createVisualShape(p.GEOM_CYLINDER, radius=r * 0.52, length=0.07, rgbaColor=[0.95, 0.95, 0.95, 1])
    p.createMultiBody(0, -1, band, [pos[0], pos[1], 0.03 + hgt * 0.5])
    box([pos[0], pos[1], 0.015], [r * 1.15, r * 1.15, 0.015], (0.08, 0.08, 0.08, 1))


W, L, H = 6.0, 7.0, 3.0                                        # room: x in [0,W], y in [0,L]
box([W / 2, L / 2, -0.01], [W / 2 + 0.5, L / 2 + 0.5, 0.01], texture=tex(carpet(), "carpet.png"))
net = tex(netwall(), "net.png")
box([W / 2, L + 0.02, H / 2], [W / 2 + 0.3, 0.01, H / 2], texture=net)            # back wall
box([-0.02, L / 2, H / 2], [0.01, L / 2 + 0.3, H / 2], texture=net)               # left wall
box([W + 0.02, L / 2, H / 2], [0.01, L / 2 + 0.3, H / 2], texture=net)            # right wall
cur = tex(curtain(), "curtain.png")
box([W / 2, L - 0.01, 0.35], [W / 2, 0.015, 0.35], texture=cur)                 # black curtain along the base
box([0.01, L / 2, 0.35], [0.015, L / 2, 0.35], texture=cur)
box([W - 0.01, L / 2, 0.35], [0.015, L / 2, 0.35], texture=cur)
box([W / 2, L / 2, H + 0.01], [W / 2 + 0.5, L / 2 + 0.5, 0.01], texture=tex(ceiling(), "ceil.png"))
for x in np.arange(0.0, W + 0.01, 1.5):                                           # black net poles
    cyl([x, L - 0.02, 0], 0.03, H, (0.05, 0.05, 0.05, 1))
for y in np.arange(0.0, L + 0.01, 1.75):
    cyl([0.02, y, 0], 0.03, H, (0.05, 0.05, 0.05, 1))
    cyl([W - 0.02, y, 0], 0.03, H, (0.05, 0.05, 0.05, 1))

# obstacles
cb1 = tex(cardboard(), "cb1.png")
cb2 = tex(cardboard(label=True), "cb2.png")
cb3 = tex(cardboard(tape=False), "cb3.png")
box([1.1, 5.6, 0.25], [0.30, 0.25, 0.25], texture=cb2, yaw=0.2)
box([1.15, 5.62, 0.68], [0.24, 0.20, 0.18], texture=cb1, yaw=-0.1)
box([1.75, 5.9, 0.20], [0.22, 0.22, 0.20], texture=cb3, yaw=0.5)
box([4.3, 2.2, 0.22], [0.26, 0.26, 0.22], texture=cb1, yaw=0.7)
box([3.3, 4.6, 0.30], [0.35, 0.22, 0.30], texture=cb2, yaw=-0.35)
box([3.3, 4.6, 0.75], [0.25, 0.18, 0.15], texture=cb3, yaw=-0.2)

for c in [(2.2, 3.0), (2.9, 3.45), (4.6, 4.1), (1.6, 2.3)]:
    cone(c)

p.loadURDF("table/table.urdf", [4.6, 5.7, 0], p.getQuaternionFromEuler([0, 0, 1.57]), globalScaling=0.75)
p.loadURDF("husky/husky.urdf", [2.3, 1.6, 0.13],
           p.getQuaternionFromEuler([0, 0, 0.9]), globalScaling=0.8)
box([5.2, 3.4, 0.06], [0.5, 0.4, 0.06], (0.55, 0.42, 0.26, 1))                    # pallet with boxes
box([5.05, 3.25, 0.37], [0.28, 0.22, 0.25], texture=cb1, yaw=0.05)
box([5.4, 3.6, 0.33], [0.2, 0.2, 0.21], texture=cb2, yaw=-0.2)
box([5.1, 3.3, 0.78], [0.22, 0.18, 0.16], texture=cb3, yaw=0.3)
cyl([0.7, 3.6, 0], 0.22, 0.62, (0.22, 0.24, 0.27, 1))                            # grey bin
cyl([0.7, 3.6, 0.62], 0.235, 0.03, (0.12, 0.12, 0.13, 1))
for (x, y, z, yaw) in [(1.0, 0.9, 0.0, 0.15), (1.0, 0.9, 0.32, 0.12), (1.62, 0.8, 0.0, -0.1)]:   # plastic crates
    box([x, y, z + 0.16], [0.3, 0.2, 0.16], (0.16, 0.17, 0.19, 1), yaw=yaw)
    box([x, y, z + 0.325], [0.31, 0.21, 0.008], (0.24, 0.25, 0.27, 1), yaw=yaw)
cyl([3.9, 3.2, 0], 0.05, 1.5, (0.04, 0.04, 0.04, 1))                              # free-standing pole + base
cyl([3.9, 3.2, 0], 0.22, 0.03, (0.04, 0.04, 0.04, 1))
box([2.6, 6.3, 0.45], [0.05, 0.4, 0.45], (0.86, 0.86, 0.84, 1), yaw=0.3)         # whiteboard-like panel
box([2.6, 6.3, 0.92], [0.06, 0.42, 0.02], (0.3, 0.3, 0.3, 1), yaw=0.3)


# ---------------------------------------------------------------- render
def render(eye, target, fov, w, h, scale=2):
    view = p.computeViewMatrix(eye, target, [0, 0, 1])
    proj = p.computeProjectionMatrixFOV(fov, w / h, 0.05, 30)
    _, _, rgb, _, _ = p.getCameraImage(w * scale, h * scale, view, proj, shadow=1,
                                       lightDirection=[2.0, -1.0, 4.0], lightColor=[1, 0.98, 0.94],
                                       lightAmbientCoeff=0.55, lightDiffuseCoeff=0.55, lightSpecularCoeff=0.08,
                                       renderer=p.ER_TINY_RENDERER)
    img = Image.fromarray(np.asarray(rgb, np.uint8).reshape(h * scale, w * scale, 4)[..., :3])
    return img.resize((w, h), Image.LANCZOS)


def finish(img, vignette=0.22, grain=3.0):
    a = np.asarray(img, float)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2))
    a *= (1 - vignette * np.clip(r - 0.35, 0, None) ** 1.6)[..., None]
    a += rng.normal(0, grain, a.shape)
    a = (a - 128) * 1.06 + 128 + 4                              # a touch of contrast
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.35))


wide = finish(render([W - 0.4, 0.25, 2.55], [2.6, 4.4, 0.35], 62, 1200, 900))
wide.save(os.path.join(OUT, "proj_room.webp"), quality=88)
cam = finish(render([3.0, 1.2, 1.0], [2.7, 4.5, 0.75], 70, 800, 600), vignette=0.12)
cam.save(os.path.join(OUT, "proj_cam.webp"), quality=88)
print("wrote proj_room.webp, proj_cam.webp")
