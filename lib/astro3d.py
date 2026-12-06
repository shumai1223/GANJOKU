"""天体 3D シーンの共通部品（描画側）。数値は model/astro.py・model/skydata.py から。"""
from __future__ import annotations
import math
import numpy as np
from .gl3d import (GL, ROOT, rot_from_z_to, rot_z, bv_to_rgb)
from model import astro as A, skydata as S

EARTH_TEX = ROOT / "cache" / "earth_day.png"
_cache = {}


def zodiac_data():
    """教科書モデル（30°ずつ）に並べた黄道12星座: {abbr: dict(segs, verts, mags, center)}"""
    if "zod" not in _cache:
        d = {}
        for a in S.ZODIAC:
            segs, verts, mags, shift = S.figure_world(a, model_zodiac=True)
            c = verts.mean(axis=0)
            d[a] = dict(segs=segs, verts=verts, mags=mags, center=c / np.linalg.norm(c))
        _cache["zod"] = d
    return _cache["zod"]


def bg_stars(skip_band=28.0):
    if ("bg", skip_band) not in _cache:
        d, mag, col = S.background_stars(5.6, skip_zodiac_band=skip_band)
        cols = col * np.clip((6.7 - mag) / 4.5, 0.25, 1.0)[:, None]
        _cache[("bg", skip_band)] = (d, cols, S.star_size_px(mag))
    return _cache[("bg", skip_band)]


def draw_bg_stars(gl: GL, skip_band=28.0):
    d, c, s = bg_stars(skip_band)
    gl.stars(d, c, s, radius=120.0)


def draw_zodiac(gl: GL, R: float, highlight: dict | None = None, base_alpha=0.55, base_color=(0.62, 0.74, 0.95), width=2.2):
    """黄道12星座の線と星。highlight={abbr: (rgb, width)} は強調。R: 星座の天球の半径。"""
    highlight = highlight or {}
    zd = zodiac_data()
    allv, allc, alls = [], [], []
    for a, z in zd.items():
        col, w, al = (highlight[a][0], highlight[a][1], 1.0) if a in highlight else (base_color, width, base_alpha)
        for seg in z["segs"]:
            gl.polyline(seg * R, color=col, width=w, alpha=al)
        allv.append(z["verts"])
        bright = np.clip((6.0 - z["mags"]) / 4.5, 0.35, 1.0)
        base = np.array(col)[None, :] * bright[:, None] * (1.0 if a in highlight else 0.85)
        allc.append(base)
        alls.append(S.star_size_px(z["mags"], 1.25 if a in highlight else 1.0))
    gl.stars(np.vstack(allv), np.vstack(allc), np.concatenate(alls), radius=R)


def earth_model(spin_deg: float):
    """地球の姿勢行列: 自転軸を地軸ベクトルへ傾け、軸まわりに spin_deg だけ（反時計回り＝西→東）回す。"""
    return rot_from_z_to(A.axis_vector()) @ rot_z(spin_deg)


def draw_earth(gl: GL, pos, radius, phi_deg, spin_deg):
    gl.sphere(pos, radius, "earth", model_rot=earth_model(spin_deg), sun_dir=A.sun_dir_from_earth(phi_deg),
              texture=EARTH_TEX)


def draw_sun(gl: GL, radius=0.9, center=(0, 0, 0)):
    gl.sphere(center, radius, "sun", color=(1.0, 0.80, 0.28))


def draw_orbit(gl: GL, R, color=(0.55, 0.66, 0.88), width=3.0, alpha=0.85, n=360):
    t = np.radians(np.linspace(0, 360, n, endpoint=False))
    gl.polyline(np.c_[R * np.cos(t), R * np.sin(t), 0 * t], color=color, width=width, alpha=alpha, closed=True)


def surface_point(center, radius, spin_deg, lat_deg, lon_deg, lift=1.0):
    """地球表面の緯度経度の点（世界座標）。地球の姿勢（地軸の傾き・自転）込み。"""
    la, lo = math.radians(lat_deg), math.radians(lon_deg)
    b = np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])
    w = earth_model(spin_deg)[:3, :3] @ b
    return np.asarray(center, float) + radius * lift * w


def lon_facing_sun(phi_deg: float, spin_deg_for_noon_lon=None):
    """経度λの地点が真昼になる自転角 θ。 body 経度 λ の点の世界方位 = λ + θ（反時計回り）。
    ここでは「軸に垂直な面に射影した太陽方向の方位角」と一致するよう θ = az_sun − λ"""
    s = A.sun_dir_from_earth(phi_deg)
    ax = A.axis_vector()
    p = s - ax * np.dot(s, ax)
    # 軸まわりの方位角は、rot_from_z_to(ax) の x 軸を基準にとる
    R = rot_from_z_to(ax)[:3, :3]
    x_axis, y_axis = R[:, 0], R[:, 1]
    return math.degrees(math.atan2(np.dot(p, y_axis), np.dot(p, x_axis))) % 360.0
