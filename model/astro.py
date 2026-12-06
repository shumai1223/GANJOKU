"""天体の計算モデル。すべての数値・位置・角度はここから導出する（シーンに手打ちしない）。

座標系（docs/CONVENTIONS.md §3）
    右手系。黄道面＝xy 平面、z＝北。太陽は原点。
    公転角 φ[°]：地球の位置 = R(cosφ, sinφ, 0)。φ は +x 軸から反時計回り（北極側から見て）に測る。
    φ=0 が春分、90 が夏至、180 が秋分、270 が冬至。
    導出: 地球から見た太陽の方向 = −(cosφ, sinφ)。黄経 λ の方向の単位ベクトルを
          u(λ) = (−cosλ, −sinλ, 0) と定義すると、太陽の黄経 λ_sun = φ になる（春分で 0°、夏至で 90°）。
          つまり春分点の方向は −x、星座（黄経 λ）の方向は u(λ)。公転とともに太陽の黄経は増える＝西→東。
    地軸: z 軸から ε=23.4° 傾け、傾きの向きは公転しても変わらない（恒星に対して固定）。
          地軸の方向 = (sinε·cosα, sinε·sinα, cosε)。夏至（φ=90）で北極が太陽側に傾くよう α を決める:
          夏至の地球は +y 側、太陽は −y 方向 → 北極が −y 側へ傾く → α = −90° 。
    地平座標（観測者）：方位角は北0°→東90°→南180°→西270°。南を向くと東は左、西は右。
"""
from __future__ import annotations
import math
from dataclasses import dataclass
import numpy as np

EPS = 23.4                   # 地軸の傾き[°]（教科書の値。実際は 23.44°）
LAT_JAPAN = 36.0             # 観測地の緯度[°N]（資料の図は北緯36°）
SEASON_PHI = {"春分": 0.0, "夏至": 90.0, "秋分": 180.0, "冬至": 270.0}
AXIS_AZIMUTH = -90.0         # 地軸が傾く向き α（上の導出）

d2r = math.radians
r2d = math.degrees


# ---------------------------------------------------------------- 公転・地軸
def earth_position(phi_deg: float, R: float = 1.0) -> np.ndarray:
    """地球の位置。反時計回り(+z側から)に φ が増える。"""
    return R * np.array([math.cos(d2r(phi_deg)), math.sin(d2r(phi_deg)), 0.0])


def sun_dir_from_earth(phi_deg: float) -> np.ndarray:
    """地球から太陽へ向かう単位ベクトル = −(cosφ, sinφ, 0)"""
    return -np.array([math.cos(d2r(phi_deg)), math.sin(d2r(phi_deg)), 0.0])


def ecliptic_dir(lam_deg: float) -> np.ndarray:
    """黄経 λ の方向の単位ベクトル u(λ) = (−cosλ, −sinλ, 0)"""
    return -np.array([math.cos(d2r(lam_deg)), math.sin(d2r(lam_deg)), 0.0])


def sun_ecliptic_longitude(phi_deg: float) -> float:
    """地球から見た太陽の黄経 λ_sun = φ（mod 360）"""
    return phi_deg % 360.0


def axis_vector(eps: float = EPS) -> np.ndarray:
    """地軸（北向き）の単位ベクトル。公転しても不変。"""
    a = d2r(AXIS_AZIMUTH)
    return np.array([math.sin(d2r(eps)) * math.cos(a), math.sin(d2r(eps)) * math.sin(a), math.cos(d2r(eps))])


def declination(phi_deg: float, eps: float = EPS) -> float:
    """太陽の赤緯 δ[°]。 sinδ = sinε · sinλ_sun（λ_sun = φ）。夏至 +23.4、冬至 −23.4、春秋分 0。"""
    return r2d(math.asin(math.sin(d2r(eps)) * math.sin(d2r(phi_deg))))


def subsolar_latitude(phi_deg: float) -> float:
    """太陽が真上に来る緯度＝赤緯（地軸と太陽光の位置関係から。axis_vector と sun_dir_from_earth の内積でも同じ）"""
    return r2d(math.asin(float(np.dot(axis_vector(), sun_dir_from_earth(phi_deg)))))


# ---------------------------------------------------------------- 太陽の高度・方位・昼の長さ
def culmination_altitude(lat: float, dec: float) -> float:
    """南中高度 = 90° − 緯度 + 赤緯（北半球で太陽が南に見える場合）。"""
    return 90.0 - lat + dec


def altitude(lat: float, dec: float, H: float) -> float:
    """高度[°]。 sin(alt)=sinφ sinδ + cosφ cosδ cosH 。H は時角[°]（南中で0、午後は正）。"""
    s = math.sin(d2r(lat)) * math.sin(d2r(dec)) + math.cos(d2r(lat)) * math.cos(d2r(dec)) * math.cos(d2r(H))
    return r2d(math.asin(max(-1.0, min(1.0, s))))


def enu(lat: float, dec: float, H: float) -> np.ndarray:
    """天体の方向の単位ベクトル (東, 北, 天頂)。
    east = −cosδ sinH,  north = sinδ cosφ − cosδ cosH sinφ,  up = sinδ sinφ + cosδ cosH cosφ
    （H=0 で子午線上、H<0 午前（東）、H>0 午後（西））"""
    la, de, h = d2r(lat), d2r(dec), d2r(H)
    return np.array([-math.cos(de) * math.sin(h),
                     math.sin(de) * math.cos(la) - math.cos(de) * math.cos(h) * math.sin(la),
                     math.sin(de) * math.sin(la) + math.cos(de) * math.cos(h) * math.cos(la)])


def azimuth(lat: float, dec: float, H: float) -> float:
    """方位角[°]（北0→東90→南180→西270）"""
    e, n, _ = enu(lat, dec, H)
    return r2d(math.atan2(e, n)) % 360.0


def hour_angle_rise(lat: float, dec: float) -> float | None:
    """日の出の時角 −H0（H0>0）。cosH0 = −tanφ tanδ 。白夜・極夜では None（常に昼なら 180、常に夜なら 0 を別途返す関数 daylength 参照）"""
    c = -math.tan(d2r(lat)) * math.tan(d2r(dec))
    if c <= -1 or c >= 1:
        return None
    return r2d(math.acos(c))


def day_length(lat: float, dec: float) -> float:
    """昼の長さ[時間]（大気差・太陽の大きさを無視）。 = 2·H0/15°。白夜は24、極夜は0。"""
    c = -math.tan(d2r(lat)) * math.tan(d2r(dec))
    if c <= -1:
        return 24.0
    if c >= 1:
        return 0.0
    return 2 * r2d(math.acos(c)) / 15.0


def sunrise_azimuth(lat: float, dec: float) -> float:
    """日の出の方位角[°]。 cosA = sinδ / cosφ（A: 北から東回り）。春秋分で 90°（真東）。"""
    c = math.sin(d2r(dec)) / math.cos(d2r(lat))
    if abs(c) > 1:
        raise ValueError("日の出・日の入りがない緯度")
    return r2d(math.acos(c))


def sunset_azimuth(lat: float, dec: float) -> float:
    return 360.0 - sunrise_azimuth(lat, dec)


def sunrise_time(lat: float, dec: float) -> float:
    """日の出の時刻[時]（真太陽時。南中12時）"""
    return 12.0 - day_length(lat, dec) / 2


def sunset_time(lat: float, dec: float) -> float:
    return 12.0 + day_length(lat, dec) / 2


def shadow_length(height: float, alt_deg: float) -> float:
    """棒のかげの長さ = 高さ / tan(太陽高度)"""
    return height / math.tan(d2r(alt_deg))


def shadow_tip_xy(height: float, lat: float, dec: float, H: float):
    """かげの先の位置 (x=東, y=北)。かげは太陽と反対向き。高度<=0 なら None。"""
    e, n, u = enu(lat, dec, H)
    if u <= 1e-9:
        return None
    L = height * math.hypot(e, n) / u        # = height / tan(alt)
    h = math.hypot(e, n)
    return (-e / h * L, -n / h * L) if h > 1e-12 else (0.0, 0.0)


# 軌跡を描く下限（太陽高度）。かげの長さ = 高さ/tan(10°) ≒ 5.67×高さ を超える時間帯は描かない。
MIN_TRACE_ALT = 10.0
MAX_SHADOW_RATIO = 1.0 / math.tan(d2r(MIN_TRACE_ALT))


def sun_path_hours(lat: float, dec: float, step_min: float = 6.0, min_alt: float = MIN_TRACE_ALT):
    """高度が min_alt 以上の時刻[時]のリスト（真太陽時）。"""
    out = []
    t = 0.0
    while t <= 24.0 + 1e-9:
        H = (t - 12.0) * 15.0
        if altitude(lat, dec, H) >= min_alt:
            out.append(t)
        t += step_min / 60.0
    return out


# ---------------------------------------------------------------- 星の日周運動
def star_enu(ra_deg: float, dec_deg: float, lat: float, lst_deg: float) -> np.ndarray:
    """恒星の方向 (東, 北, 天頂)。時角 H = LST − RA。"""
    return enu(lat, dec_deg, lst_deg - ra_deg)


DIURNAL_DEG_PER_HOUR = 15.0     # 360°/24h
ANNUAL_DEG_PER_DAY = 360.0 / 365.0 * 1.0   # 約1°/日
ANNUAL_DEG_PER_MONTH = 30.0


def hours_between_meridian_passes(delta_deg: float) -> float:
    """星が角度 delta だけ動くのにかかる時間[時] = delta / 15"""
    return delta_deg / DIURNAL_DEG_PER_HOUR


# ---------------------------------------------------------------- 月
SYNODIC_DAYS = 29.5
SIDEREAL_DAYS = 27.3


def moon_longitude(phi_deg: float, E_deg: float) -> float:
    """月の黄経 = 太陽の黄経 + 離角 E（E: 太陽の東へ測った月の離角。新月0、上弦90、満月180、下弦270）"""
    return (phi_deg + E_deg) % 360.0


def moon_illuminated_fraction(E_deg: float) -> float:
    """月の輝いている割合 = (1 − cosE)/2"""
    return (1 - math.cos(d2r(E_deg))) / 2


def moon_phase_name(E_deg: float) -> str:
    E = E_deg % 360
    names = [(0, "新月"), (45, "三日月"), (90, "上弦の月"), (135, "十日夜ごろの月"), (180, "満月"),
             (225, "十八夜ごろの月"), (270, "下弦の月"), (315, "二十六夜ごろの月")]
    return min(names, key=lambda n: min(abs(E - n[0]), 360 - abs(E - n[0])))[1]


def moon_age(E_deg: float) -> float:
    """月齢[日] ≒ E/360 × 29.5"""
    return (E_deg % 360) / 360.0 * SYNODIC_DAYS


def moon_transit_time(E_deg: float) -> float:
    """月の南中時刻[時] = 12 + E/15°（太陽の南中12時から、月は E だけ東にあるので E/15 時間遅れて南中）"""
    return (12.0 + E_deg / 15.0) % 24.0


def moon_rise_time(E_deg: float) -> float:
    """月の出の時刻[時] ≒ 南中 − 6時間（教科書の近似。赤道付近・赤緯0の月）"""
    return (moon_transit_time(E_deg) - 6.0) % 24.0


def moon_set_time(E_deg: float) -> float:
    return (moon_transit_time(E_deg) + 6.0) % 24.0


MOON_EAST_DEG_PER_DAY = 360.0 / SYNODIC_DAYS     # 同時刻に見える月が1日に東へ動く角 ≒ 12.2°
MOON_DELAY_MIN_PER_DAY = MOON_EAST_DEG_PER_DAY / 15.0 * 60.0   # 月の出が遅れる分 ≒ 49 分


def moon_bright_side(E_deg: float) -> str:
    """北半球から見たときの月の輝く側。満ちていく月(0<E<180)は右側、欠けていく月は左側。"""
    E = E_deg % 360
    if E in (0.0,):
        return "none"
    return "right" if 0 < E < 180 else ("left" if E > 180 else "full")


# ---------------------------------------------------------------- 日食・月食の幾何（模式図。縮尺は実際と違う）
@dataclass(frozen=True)
class EclipseGeom:
    """x 軸上に 太陽(x=0) — 月(x=D) — 地球(x=D+d) を置く。
    Rs, Rm, Re: 太陽・月・地球の半径。D: 太陽–月の距離。d: 月–地球の距離。（模式図の単位）"""
    Rs: float
    Rm: float
    Re: float
    D: float
    d: float

    @property
    def umbra_len(self) -> float:
        """本影の長さ（月の中心から先端まで）= D·Rm/(Rs−Rm)  （内接線の相似）"""
        return self.D * self.Rm / (self.Rs - self.Rm)

    @property
    def penumbra_half_angle(self):
        return math.atan((self.Rs + self.Rm) / self.D)

    @property
    def umbra_half_angle(self):
        return math.atan((self.Rs - self.Rm) / self.D)

    def umbra_radius_at(self, x_from_moon: float) -> float:
        """月から x だけ離れた位置の本影の半径（先端で0）。 = Rm − x·(Rs−Rm)/D  （負なら反本影側）"""
        return self.Rm - x_from_moon * (self.Rs - self.Rm) / self.D

    def penumbra_radius_at(self, x_from_moon: float) -> float:
        return self.Rm + x_from_moon * (self.Rs + self.Rm) / self.D

    @property
    def umbra_tip_margin(self) -> float:
        """本影の先端が地球の表面(月側の点)より奥に届く長さ = umbra_len − (d − Re)"""
        return self.umbra_len - (self.d - self.Re)

    @property
    def apparent_moon(self) -> float:
        return self.Rm / self.d

    @property
    def apparent_sun(self) -> float:
        return self.Rs / (self.D + self.d)

    def kind(self) -> str:
        if self.umbra_tip_margin >= 0.1 * self.Re and self.apparent_moon > self.apparent_sun:
            return "皆既"
        if self.umbra_tip_margin < 0 and self.apparent_moon < self.apparent_sun:
            return "金環"
        return "その他"


# 模式図用パラメータ（Rs>Re>Rm、D>d の順序は実際と同じ。大きさ・距離の比は実際と違う）
ECLIPSE_TOTAL = EclipseGeom(Rs=1.0, Rm=0.12, Re=0.28, D=14.0, d=1.5)
ECLIPSE_ANNULAR = EclipseGeom(Rs=1.0, Rm=0.12, Re=0.28, D=14.0, d=2.4)

# 実際の値（km）。教科書: 太陽の直径=月の約400倍、距離も約400倍
REAL = dict(Rs=696_000.0, Rm=1_737.4, Re=6_371.0, D=1.496e8, d_mean=384_400.0, d_perigee=357_000.0, d_apogee=406_000.0)

MOON_ORBIT_INCLINATION = 5.0   # 月の公転面は黄道面に対して約5°傾く


# ---------------------------------------------------------------- 金星
VENUS_A = 0.72     # 公転半径[AU]（地球=1）
VENUS_PERIOD_YEARS = 0.62
MAX_ELONGATION = math.degrees(math.asin(VENUS_A))      # 約46° → 教科書は約47°


def venus_state(phi_earth_deg: float, phi_venus_deg: float):
    """金星の見え方。地球・金星の公転角（+x から反時計回り）から、
    距離[AU]・離角[°]（太陽の東側が正＝よいの明星）・輝く割合・見かけの大きさ（距離の逆数）を返す。"""
    E = earth_position(phi_earth_deg, 1.0)
    V = earth_position(phi_venus_deg, VENUS_A)
    ev = V - E
    es = -E
    dist = float(np.linalg.norm(ev))
    ang_ev = math.atan2(ev[1], ev[0])
    ang_es = math.atan2(es[1], es[0])
    # 黄経 λ は u(λ)=(−cosλ,−sinλ) → λ = atan2(−y,−x)
    lam_v = r2d(math.atan2(-ev[1], -ev[0])) % 360
    lam_s = r2d(math.atan2(-es[1], -es[0])) % 360
    elong = (lam_v - lam_s + 180) % 360 - 180      # >0: 金星が太陽の東（よいの明星）
    # 位相角 i: 太陽-金星-地球 の角。輝く割合 = (1+cos i)/2
    sv = -V
    ve = E - V
    cos_i = float(np.dot(sv, ve) / (np.linalg.norm(sv) * np.linalg.norm(ve)))
    frac = (1 + cos_i) / 2
    return dict(dist=dist, elongation=elong, frac=frac, size=1.0 / dist,
                star="よいの明星" if elong > 0 else "明けの明星")


def venus_visible_direction(elong_deg: float) -> str:
    """金星が見える方角と時間帯。elong>0（太陽の東）→ 夕方の西、elong<0 → 明け方の東。"""
    return "夕方、西の空" if elong_deg > 0 else "明け方、東の空"


def enu_vec(lat: float, dec_deg, H_deg) -> np.ndarray:
    """enu() のベクトル版。dec_deg, H_deg は同じ形の配列 → (..., 3) の (東, 北, 天頂)。"""
    la = d2r(lat)
    de, h = np.radians(np.asarray(dec_deg, float)), np.radians(np.asarray(H_deg, float))
    return np.stack([-np.cos(de) * np.sin(h),
                     np.sin(de) * math.cos(la) - np.cos(de) * np.cos(h) * math.sin(la),
                     np.sin(de) * math.sin(la) + np.cos(de) * np.cos(h) * math.cos(la)], -1)


def stars_enu(lat: float, ra_deg, dec_deg, lst_deg: float) -> np.ndarray:
    """恒星の (東,北,天頂)。時角 H = 恒星時 − 赤経。恒星時 lst_deg は時間とともに 15°/時 で単調に増える。"""
    return enu_vec(lat, dec_deg, lst_deg - np.asarray(ra_deg, float))
