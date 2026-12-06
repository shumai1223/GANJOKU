"""星・星座の実データ（Hipparcos 由来の d3-celestial）を、本プロジェクトの座標系に変換する。

赤道座標(RA α, Dec δ) → 黄道座標(λ, β)（傾き ε は地軸の傾き EPS と同じ値を使う → 天の北極 = 地軸の方向になる）
    sinβ = sinδ cosε − cosδ sinε sinα
    λ = atan2( sinα cosε cosδ + sinδ sinε ,  cosα cosδ )
世界座標（黄道面=xy、z=北）への変換:  v = ( cosβ·(−cosλ),  cosβ·(−sinλ),  sinβ )   （model/astro.py の u(λ)）
検算: 天の北極 (δ=90°) → (0, −sinε, cosε) = astro.axis_vector()
"""
from __future__ import annotations
import math
import numpy as np
from . import astro as A

EPS = A.EPS

# IAU略号 → 日本語名（資料に出る星座。ラベルはこの表から）
JA = {
    "Ari": "おひつじ座", "Tau": "おうし座", "Gem": "ふたご座", "Cnc": "かに座", "Leo": "しし座", "Vir": "おとめ座",
    "Lib": "てんびん座", "Sco": "さそり座", "Sgr": "いて座", "Cap": "やぎ座", "Aqr": "みずがめ座", "Psc": "うお座",
    "Ori": "オリオン座", "Cas": "カシオペヤ座", "UMa": "おおぐま座", "UMi": "こぐま座", "Peg": "ペガスス座",
    "And": "アンドロメダ座", "Cyg": "はくちょう座", "Lyr": "こと座", "Aql": "わし座", "CMa": "おおいぬ座",
    "CMi": "こいぬ座", "Boo": "うしかい座", "Per": "ペルセウス座", "Aur": "ぎょしゃ座", "Cep": "ケフェウス座",
}
ZODIAC = ["Ari", "Tau", "Gem", "Cnc", "Leo", "Vir", "Lib", "Sco", "Sgr", "Cap", "Aqr", "Psc"]   # 黄経の増える順
# 教科書モデル: 黄道12星座を30°ずつ。k番目(Ari=1,…,Psc=12)の中心の黄経 = 30°×k
#   → 太陽は 春分:うお座(0°) 夏至:ふたご座(90°) 秋分:おとめ座(180°) 冬至:いて座(270°) の方向。
MODEL_CENTER_LON = {a: (30.0 * (i + 1)) % 360.0 for i, a in enumerate(ZODIAC)}


def equ_to_ecl(ra_deg, dec_deg, eps=EPS):
    a, d, e = np.radians(ra_deg), np.radians(dec_deg), math.radians(eps)
    sb = np.sin(d) * math.cos(e) - np.cos(d) * math.sin(e) * np.sin(a)
    lam = np.arctan2(np.sin(a) * math.cos(e) * np.cos(d) + np.sin(d) * math.sin(e), np.cos(a) * np.cos(d))
    return np.degrees(lam) % 360.0, np.degrees(np.arcsin(sb))


def ecl_to_world(lam_deg, beta_deg):
    l, b = np.radians(lam_deg), np.radians(beta_deg)
    return np.stack([np.cos(b) * -np.cos(l), np.cos(b) * -np.sin(l), np.sin(b)], -1)


def equ_to_world(ra_deg, dec_deg):
    lam, beta = equ_to_ecl(ra_deg, dec_deg)
    return ecl_to_world(lam, beta)


def world_to_ecl(v):
    v = np.asarray(v, float)
    lam = np.degrees(np.arctan2(-v[..., 1], -v[..., 0])) % 360.0
    beta = np.degrees(np.arcsin(np.clip(v[..., 2] / np.linalg.norm(v, axis=-1), -1, 1)))
    return lam, beta


def circ_mean_deg(angles):
    a = np.radians(angles)
    return math.degrees(math.atan2(np.sin(a).mean(), np.cos(a).mean())) % 360.0


def figure_points(abbr):
    """星座線の全頂点 (RA, Dec) の配列"""
    from lib.gl3d import load_sky
    sky = load_sky()
    pts = [p for seg in sky["lines"][abbr] for p in seg]
    return np.array(pts)


def real_center_lon(abbr):
    pts = figure_points(abbr)
    lam, _ = equ_to_ecl(pts[:, 0], pts[:, 1])
    return circ_mean_deg(lam)


def rot_z_world(v, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])
    return np.asarray(v) @ R.T


def figure_world(abbr, model_zodiac=False):
    """星座線（世界座標の単位ベクトル列のリスト）と頂点の星の等級。
    model_zodiac=True: 黄道12星座を、中心の黄経が 30°×k になるよう z 軸まわりに回して配置する（教科書モデル）。
    回転なので図形の形・黄緯は実際のまま。"""
    from lib.gl3d import load_sky
    sky = load_sky()
    shift = 0.0
    if model_zodiac and abbr in MODEL_CENTER_LON:
        # 回転量は「実際の黄経の中心 → モデルの中心」（-180..180 に正規化）
        shift = (MODEL_CENTER_LON[abbr] - real_center_lon(abbr) + 180) % 360 - 180
    # 頂点の星の等級（最も近い恒星）
    sv = equ_to_world(sky["ra"], sky["dec"])
    segs, verts, mags = [], [], []
    for seg in sky["lines"][abbr]:
        arr = np.array(seg)
        w = equ_to_world(arr[:, 0], arr[:, 1])
        w = rot_z_world(w, shift)
        segs.append(w)
        for p in w:
            verts.append(p)
    verts = np.array(verts)
    for p in (verts if shift == 0 else rot_z_world(verts, -shift)):
        j = int(np.argmax(sv @ p))
        mags.append(float(sky["mag"][j]) if float(sv[j] @ p) > math.cos(math.radians(0.6)) else 5.0)
    return segs, verts, np.array(mags), shift


def figure_center(abbr, model_zodiac=False):
    _, v, _, _ = figure_world(abbr, model_zodiac)
    c = v.mean(axis=0)
    return c / np.linalg.norm(c)


def background_stars(max_mag=5.5, skip_zodiac_band=None):
    """背景の恒星（世界座標の方向、等級、色）。skip_zodiac_band=β の絶対値の上限[°]: その帯の星は出さない。"""
    from lib.gl3d import load_sky, bv_to_rgb
    sky = load_sky()
    m = sky["mag"] <= max_mag
    d = equ_to_world(sky["ra"][m], sky["dec"][m])
    mag, col = sky["mag"][m], bv_to_rgb(sky["bv"][m])
    if skip_zodiac_band is not None:
        _, beta = world_to_ecl(d)
        k = np.abs(beta) > skip_zodiac_band
        d, mag, col = d[k], mag[k], col[k]
    return d, mag, col


def star_size_px(mag, scale=1.0):
    """見かけの等級 → 点の大きさ[px]（明るい星ほど大きい）"""
    return (1.6 + 5.2 * np.clip((6.0 - mag) / 7.4, 0, 1) ** 1.3 * 2.2) * scale


def asterism_big_dipper():
    """北斗七星（おおぐま座の7星）の HIP 番号（柄の先から）。実位置は stars から引く。"""
    return {"dubhe": 54061, "merak": 53910, "phecda": 58001, "megrez": 59774, "alioth": 62956, "mizar": 65378, "alkaid": 67301}


def hip_world(hip):
    from lib.gl3d import load_sky
    sky = load_sky()
    i = int(np.where(sky["hip"] == hip)[0][0])
    return equ_to_world(sky["ra"][i], sky["dec"][i])
