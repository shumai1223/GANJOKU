"""観測者の目で見る星空（地平座標）。世界座標は x=東, y=北, z=天頂。南を向くと東が左・西が右になる。
星の位置は model.astro.stars_enu（実際の恒星 + 恒星時）から。時間は恒星時 lst[°]（15°/時、単調増加）で与える。"""
from __future__ import annotations
import math
import numpy as np
from .gl3d import GL, Camera, load_sky, bv_to_rgb
from model import astro as A, skydata as S

LAT = A.LAT_JAPAN
_cache = {}

COMPASS = {"北": 0.0, "東": 90.0, "南": 180.0, "西": 270.0}


def az_dir(az_deg: float, alt_deg: float = 0.0) -> np.ndarray:
    """方位角（北0→東90→南180→西270）・高度から単位ベクトル (東, 北, 天頂)。"""
    a, h = math.radians(az_deg), math.radians(alt_deg)
    return np.array([math.sin(a) * math.cos(h), math.cos(a) * math.cos(h), math.sin(h)])


def view_camera(az_deg: float, alt_deg: float = 32.0, fov: float = 62.0, aspect=16 / 9, shift=(0.0, 0.0)):
    """観測者（原点, 目の高さ0.02）が方位 az・仰角 alt の方へ向く。"""
    pos = np.array([0.0, 0.0, 0.02])
    return Camera(pos, pos + az_dir(az_deg, alt_deg), (0, 0, 1), fov=fov, aspect=aspect, shift=shift)


def sky_stars(max_mag=5.0):
    if max_mag not in _cache:
        sky = load_sky()
        m = sky["mag"] <= max_mag
        _cache[max_mag] = (sky["ra"][m], sky["dec"][m], sky["mag"][m], bv_to_rgb(sky["bv"][m]))
    return _cache[max_mag]


def draw_sky(gl: GL, lst_deg: float, max_mag=5.0, lat=LAT, size_scale=1.9):
    ra, dec, mag, col = sky_stars(max_mag)
    d = A.stars_enu(lat, ra, dec, lst_deg)
    up = d[:, 2] > -0.02
    cols = col * np.clip((6.6 - mag) / 3.6, 0.45, 1.0)[:, None]
    gl.stars(d[up], cols[up], S.star_size_px(mag[up], 1.15 * size_scale), radius=100.0)


def draw_ground(gl: GL, color=(0.045, 0.065, 0.05), rim=(0.30, 0.45, 0.35), r=60.0):
    """地平線の下を隠す暗い半球（星は地平線より下では見えない）。地平線の上には、薄い空の明るみを重ねて地平線を見やすくする。"""
    t0 = np.radians(np.linspace(0, 360, 73))
    for alt in (20, 17, 14, 11.5, 9.5, 7.5, 6, 4.5, 3.2, 2.2, 1.4, 0.7):
        a = math.radians(alt)
        ring = []
        for i in range(72):
            u, v = i, i + 1
            p0 = [r * math.cos(t0[u]), r * math.sin(t0[u]), 0.0]
            p1 = [r * math.cos(t0[v]), r * math.sin(t0[v]), 0.0]
            q0 = [r * math.cos(a) * math.cos(t0[u]), r * math.cos(a) * math.sin(t0[u]), r * math.sin(a)]
            q1 = [r * math.cos(a) * math.cos(t0[v]), r * math.cos(a) * math.sin(t0[v]), r * math.sin(a)]
            ring += [[p0, p1, q1], [p0, q1, q0]]
        gl.mesh(np.array(ring), color=(0.16, 0.22, 0.36), alpha=0.05, depth_test=False)
    n_az, rings = 72, 6
    tris = []
    for k in range(rings):
        z0, z1 = -math.sin(math.radians(90.0 * k / rings)), -math.sin(math.radians(90.0 * (k + 1) / rings))
        r0, r1 = math.cos(math.radians(90.0 * k / rings)), math.cos(math.radians(90.0 * (k + 1) / rings))
        for i in range(n_az):
            a0, a1 = 2 * math.pi * i / n_az, 2 * math.pi * (i + 1) / n_az
            p00 = [r * r0 * math.cos(a0), r * r0 * math.sin(a0), r * z0]
            p01 = [r * r0 * math.cos(a1), r * r0 * math.sin(a1), r * z0]
            p10 = [r * r1 * math.cos(a0), r * r1 * math.sin(a0), r * z1]
            p11 = [r * r1 * math.cos(a1), r * r1 * math.sin(a1), r * z1]
            tris += [[p00, p01, p11], [p00, p11, p10]]
    gl.mesh(np.array(tris), color=color, alpha=1.0, depth_test=False)
    t = np.radians(np.linspace(0, 360, 181))
    gl.polyline(np.c_[r * np.cos(t), r * np.sin(t), 0 * t], color=rim, width=3.0, alpha=1.0, depth=False)


def trail(lat, ra, dec, lst0, lst1, n=None, step_deg=1.0):
    """1つの星の軌跡（lst0→lst1 の間）。(N,3) ENU。地平線より下は NaN にせず切る（呼び出し側で z<0 を除く）。"""
    n = n or max(2, int(abs(lst1 - lst0) / step_deg) + 1)
    L = np.linspace(lst0, lst1, n)
    return A.stars_enu(lat, np.full(n, ra), np.full(n, dec), 0.0 + L)


def draw_trails(gl: GL, lst0, lst1, stars, lat=LAT, width=2.2, alpha=0.8, step_deg=1.0, color=None):
    """stars: [(ra, dec, mag, rgb)] の軌跡を引く。地平線より下の部分は描かない（切れ目で分割）。"""
    for ra, dec, mag, rgb in stars:
        pts = trail(lat, ra, dec, lst0, lst1, step_deg=step_deg)
        up = pts[:, 2] > 0.0
        # 連続する「地平線より上」の区間ごとに線を引く
        i = 0
        while i < len(pts):
            if not up[i]:
                i += 1; continue
            j = i
            while j < len(pts) and up[j]:
                j += 1
            seg = pts[i:j] * 99.0
            if len(seg) >= 2:
                w = width * (0.7 + 0.5 * np.clip((5.0 - mag) / 4.0, 0, 1))
                gl.polyline(seg, color=color or tuple(rgb), width=w, alpha=alpha, depth=False)
            i = j


def bright_in_view(cam: Camera, lst_deg, max_mag=3.6, lat=LAT, margin=1.0):
    """時刻 lst に視野に入る明るい星（軌跡用）。"""
    ra, dec, mag, col = sky_stars(max_mag)
    d = A.stars_enu(lat, ra, dec, lst_deg)
    x, y, ok, w = zip(*[cam.project1(p * 99.0) for p in d]) if len(d) else ([], [], [], [])
    sel = [i for i in range(len(d)) if ok[i] and abs(x[i]) < margin * 8.2 and abs(y[i]) < margin * 4.6 and d[i][2] > 0]
    return [(ra[i], dec[i], mag[i], col[i]) for i in sel]
