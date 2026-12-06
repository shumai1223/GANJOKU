"""天体・問題解説（2D・後半）の答えと、図を描くための数値。シーンに数値を手打ちしない。

対象: 問題集 p198–205（月・日食月食・金星・課題31〜33）と、太陽・太陽系の基本演習・練習問題1〜3。
計算の源は model/astro.py（月・金星・日食の幾何）。ここは「問題ごとの設定（図の位置）」と「答え」を持つ。

【規約】（docs/CONVENTIONS.md）
  月の離角 E = 太陽の東へ測った月の角（新月0°、上弦90°、満月180°、下弦270°）。北半球から見て
  0<E<180（満ちていく月）は右側が光る。公転は北極側から見て反時計回り＝西から東。
  金星の「離角」elong > 0 は太陽の東側＝よいの明星（夕方・西の空・輝く側は右＝太陽側）。
"""
from __future__ import annotations
import math
from fractions import Fraction as Fr
from model import astro as A

d2r, r2d = math.radians, math.degrees

# =====================================================================
# 1. 月の位相（図1の位置 → 月の離角 E → 見える形・時刻・方角）
# =====================================================================
# 練習問題1（p201）図1: 太陽は右(+x)。G が太陽側（新月）。公転は反時計回り（G→H→A→B→…）
ELONG_P1 = {"G": 0.0, "H": 45.0, "A": 90.0, "B": 135.0, "C": 180.0, "D": 225.0, "E": 270.0, "F": 315.0}
# 練習問題2（p202）図1: 太陽の光は左から。B が太陽側（新月）。公転は反時計回り（B→C→D→…）
ELONG_P2 = {"B": 0.0, "C": 45.0, "D": 90.0, "E": 135.0, "F": 180.0, "G": 225.0, "H": 270.0, "A": 315.0}
# 練習問題3（p202）図: 太陽の位置は左。月食は地球をはさんで太陽の反対側（満月）。
# 図のどちらも「画面上の月の位置の角度」＝ 太陽の方向の角 ＋ E（反時計回りに増える）
SUN_SCREEN_ANGLE_P1 = 0.0       # 太陽は右（+x）
SUN_SCREEN_ANGLE_P2 = 180.0     # 太陽は左（−x）


def moon_screen_angle(E: float, sun_angle_deg: float) -> float:
    """北極側から見た図での月の位置角（+x から反時計回り）。太陽の方向 + E。"""
    return (sun_angle_deg + E) % 360.0


def moon_glyph(E: float) -> dict:
    """地球（北半球）から見た月の形。kind: new/crescent/half/gibbous/full、side: R(右が光る)/L/None、frac: 輝く割合。
    frac = (1 − cosE)/2。 0<E<180 は右、180<E<360 は左が光る。"""
    E = E % 360.0
    frac = A.moon_illuminated_fraction(E)
    if min(E, 360 - E) < 1e-9:
        return dict(kind="new", side=None, frac=0.0)
    if abs(E - 180) < 1e-9:
        return dict(kind="full", side=None, frac=1.0)
    Ee = E if E < 180 else 360 - E
    side = "R" if E < 180 else "L"
    if abs(Ee - 90) < 1e-9:
        kind = "half"
    else:
        kind = "crescent" if Ee < 90 else "gibbous"
    return dict(kind=kind, side=side, frac=frac)


# 練習問題1 図2（㋐〜㋗）の形。キー＝記号、値＝(kind, side)
FIG2_P1 = {"ア": ("crescent", "R"), "イ": ("crescent", "L"), "ウ": ("gibbous", "R"), "エ": ("gibbous", "L"),
           "オ": ("half", "R"), "カ": ("half", "L"), "キ": ("full", None), "ク": ("new", None)}


def glyph_symbol(E: float) -> str:
    """離角 E の月に当たる 図2 の記号。"""
    g = moon_glyph(E)
    for k, (kind, side) in FIG2_P1.items():
        if kind == g["kind"] and side == g["side"]:
            return k
    raise ValueError(E)


def nearest_cardinal(az_deg: float) -> str:
    """方位角[°]（北0→東90→南180→西270）を、東・南・西のうち最も近いものにする。"""
    cand = {"東": 90.0, "南": 180.0, "西": 270.0}
    return min(cand, key=lambda k: min(abs(az_deg - cand[k]), 360 - abs(az_deg - cand[k])))


def moon_sky_at(E: float, clock_h: float, lat: float = A.LAT_JAPAN) -> dict:
    """時刻 clock_h[時]（太陽の南中＝12時）の月の高度・方位。月の赤緯0の近似（教科書の近似）。
    月の南中時刻 = 12 + E/15。時角 H = 15°×(clock − 南中時刻)。"""
    transit = A.moon_transit_time(E)
    H = (15.0 * (clock_h - transit) + 180.0) % 360.0 - 180.0
    alt = A.altitude(lat, 0.0, H)
    az = A.azimuth(lat, 0.0, H)
    return dict(H=H, alt=alt, az=az, dir=nearest_cardinal(az), transit=transit)


def moon_visible_slot(E: float) -> dict:
    """その月が見られる時間帯（夕方 or 明け方）と方角。
    0<E<180: 日没(18時)に月は空にある → 夕方。180<E<360: 日の出(6時)に月は空にある → 明け方。
    方角は その時刻の月の方位を 東・南・西 から選ぶ。新月・満月付近は見えにくい。"""
    if 0 < E % 360 < 180:
        s = moon_sky_at(E, 18.0)
        return dict(when="夕方", clock=18.0, **s)
    s = moon_sky_at(E, 6.0)
    return dict(when="明け方", clock=6.0, **s)


def p1_answers() -> dict:
    """練習問題1（p201）の答え。"""
    ans = {}
    # (1) ㋐ の月 → 離角
    E_a = next(E for E in ELONG_P1.values() if glyph_symbol(E) == "ア")
    slot = moon_visible_slot(E_a)
    choices = {("明け方", "東"): "ア", ("夕方", "東"): "イ", ("明け方", "西"): "ウ", ("夕方", "西"): "エ"}
    ans["1"] = dict(E=E_a, pos=[k for k, v in ELONG_P1.items() if v == E_a][0], slot=slot,
                    choice=choices[(slot["when"], slot["dir"])])
    # (2) ㋔→ 上弦の月?  図2 のカ と キ
    ans["2"] = {k: A.moon_phase_name(next(E for E in ELONG_P1.values() if glyph_symbol(E) == k)) for k in ("オ", "カ", "キ", "ク")}
    # (3) イ, ウ, カ, ク の位置
    ans["3"] = {k: [p for p, E in ELONG_P1.items() if glyph_symbol(E) == k][0] for k in ("イ", "ウ", "カ", "ク")}
    # (4) オ と キ が南中する時刻
    when = {18.0: "ウ", 0.0: "エ", 6.0: "ア", 12.0: "イ"}  # 夕方=18時(ウ)、真夜中=0時(エ)、明け方=6時(ア)、正午=12時(イ)
    ans["4"] = {}
    for k in ("オ", "キ"):
        E = next(E for E in ELONG_P1.values() if glyph_symbol(E) == k)
        ans["4"][k] = dict(E=E, transit=A.moon_transit_time(E), choice=when[A.moon_transit_time(E)])
    # (5) 日没直後の月: 日がたつにつれ 西→東、輝く部分は大きくなる
    ans["5"] = dict(east_shift=True, grows=sunset_phase_grows(), choice1="イ", choice2="ア")
    # (6) 月の出の時刻が遅くなる（1日に約50分）
    ans["6"] = dict(delay_min=A.MOON_DELAY_MIN_PER_DAY)
    # (7) 同じ半月 → 約29.5日 → 4週間
    ans["7"] = dict(days=A.SYNODIC_DAYS, weeks=A.SYNODIC_DAYS / 7, choice="エ")
    # (8) p点: 月は公転と同じ向き・同じ周期で自転 → いつも p が地球側
    ans["8"] = {"C": moon_surface_point("C"), "E": moon_surface_point("E")}
    return ans


def sunset_phase_grows() -> bool:
    """日没直後(18時)に月が見える 0<E<180 の範囲で、E が増えると輝く割合も増える（かつ高度が高い→低い東へ）。"""
    xs = [20, 40, 60, 80, 100, 120, 140, 160]
    f = [A.moon_illuminated_fraction(e) for e in xs]
    return all(b > a for a, b in zip(f, f[1:]))


def sunset_moon_azimuths() -> list:
    """日没時(18時)の月の方位角[°]。E が増えるほど 西(270°付近)→南(180°)→東(90°付近) へ減る＝西から東へ移る。"""
    return [(E, moon_sky_at(E, 18.0)["az"]) for E in (30, 60, 90, 120, 150)]


def moon_surface_point(pos: str) -> str:
    """問(8): 月の表面の点。A での p は地球に向く点。月は公転の向き・周期と同じ向き・周期で自転するので、
    p は常に地球側。位置角 θ（図1）のとき、月から地球へ向かう方向の角 = θ+180°。
    a=90°(上), b=180°(左), c=270°(下), d=0°(右)、e=90°, f=180°, g=270°, h=0° に対応。"""
    theta = moon_screen_angle(ELONG_P1[pos], SUN_SCREEN_ANGLE_P1)
    toward_earth = (theta + 180.0) % 360.0
    names = {"C": {0: "d", 90: "a", 180: "b", 270: "c"}, "E": {0: "h", 90: "e", 180: "f", 270: "g"}}[pos]
    return names[int(round(toward_earth)) % 360]


def p_point_direction(E: float) -> float:
    """問(8)の p 点の向き（図1で月の中心から見た角）。A(E=90) で地球側＝下(270°)。公転した角 (E−90°) だけ自転で回る。"""
    return (270.0 + (E - 90.0)) % 360.0


# =====================================================================
# 2. 日食・月食
# =====================================================================
def p2_answers() -> dict:
    """練習問題2（p202）。図1: 光は左から。月の位置の角 = 180°+E。"""
    ans = {}
    ans["1"] = [p for p, E in ELONG_P2.items() if E == 0.0][0]          # B
    ans["2"] = "新月"
    # (3) 1週間後の月: E = 360/29.5 × 7
    E7 = 360.0 / A.SYNODIC_DAYS * 7                      # 85.4° ≒ 上弦（1週間 ≒ 周期の1/4）
    E_q = 45.0 * round(E7 / 45.0)                        # 図に描く月は最も近い 45° きざみ（90° の半月）
    g = moon_glyph(E_q)
    slot = moon_visible_slot(E7)
    choices = {("夕方", "西"): "ア", ("夕方", "南"): "イ", ("明け方", "東"): "ウ", ("明け方", "南"): "エ"}
    ans["3"] = dict(E=E7, E_draw=E_q, name=A.moon_phase_name(E7), glyph=g, slot=slot, choice=choices[(slot["when"], slot["dir"])],
                    pos=min(ELONG_P2, key=lambda k: abs(ELONG_P2[k] - 90)))   # D 付近（上弦）
    # (4) 太陽が欠ける理由: 月が反時計回りに公転 → 太陽の西側(右)から欠ける
    ans["4"] = dict(c1="イ", c2="イ")
    return ans


def p3_answers() -> dict:
    """練習問題3（p202）月食。"""
    umb_r = lunar_umbra_radius_over_moon_radius()
    days = A.SYNODIC_DAYS / 2                             # 満月 → 次の新月は 半周期 ≒ 14.75日
    opts = {"ア": 7, "イ": 14, "ウ": 21, "エ": 30}
    choice5 = min(opts, key=lambda k: abs(opts[k] - days))
    return dict(moon_pos="地球をはさんで太陽の反対側", name=A.moon_phase_name(180.0), glyph=[k for k, v in LUNAR_OPTIONS.items() if lunar_option_physical(v)][0], umbra_over_moon=umb_r,
                days_to_new=days, choice5=choice5)


# 月食の見え方の選択肢（p202 練習3(4)）。欠け際（地球の影の縁）の形の種類
LUNAR_OPTIONS = {"ア": "inner_disc", "イ": "straight", "ウ": "curve_toward_dark", "エ": "curve_toward_lit"}


def lunar_option_physical(boundary: str) -> bool:
    """地球の本影は 半径 ≒ 2.65 × 月の半径 の円（月より大きい）。よって
      ・影は月の内側に小さな円としては現れない（inner_disc は×）、
      ・欠け際は直線ではなく円の弧（straight は×）、
      ・弧は 影の中心から遠い側＝光っている側へふくらむ。曲率の中心は暗い側（curve_toward_lit が○）。
        暗い側へふくらむ弧は 月の満ち欠けの欠け際（ゆるやかな楕円の terminator）の形で、月食ではない。"""
    return boundary == "curve_toward_lit"


def lunar_umbra_radius_over_moon_radius() -> float:
    """月の距離での地球の本影の半径 ÷ 月の半径。 = (Re − d·(Rs−Re)/D) / Rm  （相似）≒ 2.65。"""
    r = A.REAL
    return (r["Re"] - r["d_mean"] * (r["Rs"] - r["Re"]) / r["D"]) / r["Rm"]


def lunar_dark_region(center_offset: tuple[float, float]) -> dict:
    """月（半径1、原点）に地球の本影（半径 umbra_over_moon、中心 center_offset）がかかった状態。
    影の縁は『地球の影の円』の一部＝月から見て 影の中心とは反対側（光っている側）へふくらむ弧。
    戻り値: 円の半径と中心。"""
    return dict(R=lunar_umbra_radius_over_moon_radius(), cx=center_offset[0], cy=center_offset[1])


def solar_apparent_ratio() -> Fr:
    """太陽と月の見かけの大きさ（直径÷距離）の比 = (D_sun/D_moon) ÷ (d_sun/d_moon)。教科書の400÷400 = 1。"""
    return Fr(400, 400)


def lunar_eclipse_stage_offsets():
    """月食の進み方（月が地球の本影を西から東へ通る）。月の相対位置 x = 影の中心に対する月の中心の x。
    月は東（画面で左、南向き）へ進むので、影の中心に対し 月は 右（西側, x>0）→ 左 へ動く。
    部分食の始まり: |x| = R+1（接する）、皆既の始まり: |x| = R−1。"""
    R = lunar_umbra_radius_over_moon_radius()
    return dict(R=R, contact1=R + 1.0, total_begin=R - 1.0, mid=0.0, total_end=-(R - 1.0), contact4=-(R + 1.0))


# =====================================================================
# 3. 金星・水星
# =====================================================================
def venus_info(phi_earth: float, phi_venus: float, a: float | None = None) -> dict:
    """金星の見え方。A.venus_state（距離・離角・輝く割合・見かけの大きさ）に、見える時刻・向きを足す。
    elong>0: 太陽の東 → よいの明星、夕方・西、輝く側は右（太陽側）で左(東)が欠ける。"""
    s = A.venus_state(phi_earth, phi_venus)
    elong = s["elongation"]
    inf_conj = s["dist"] < 0.31 and abs(elong) < 3.0
    sup_conj = s["dist"] > 1.69
    side = "R" if elong > 0 else "L"
    frac = s["frac"]
    if inf_conj or sup_conj or abs(elong) < 5:
        visible = False
    else:
        visible = True
    # 形の種類
    if frac < 0.49:
        kind = "crescent"
    elif frac > 0.51:
        kind = "gibbous"
    else:
        kind = "half"
    return dict(dist=s["dist"], elong=elong, frac=frac, size=s["size"], star=s["star"], side=side, kind=kind,
                visible=visible, when="夕方" if elong > 0 else "明け方", direction="西" if elong > 0 else "東")


def venus_tangent_phi(phi_earth: float, east: bool = True, a: float = A.VENUS_A) -> float:
    """地球から金星の軌道に接線を引いた点（最大離角）。cos(φ_v − φ_e) = a。
    東側（よいの明星）なら φ_v = φ_e − acos(a)（金星の公転角が地球より遅れている側）。"""
    d = r2d(math.acos(a))
    return (phi_earth - d) % 360.0 if east else (phi_earth + d) % 360.0


# 練習問題4（p203）: 地球は下(φ=270°)。ア〜エ の金星の位置角（図から: 左上135°・右上45°・左下225°・右下315°）
PHI_EARTH_BOTTOM = 270.0
P4_OPTIONS = {"ア": 135.0, "イ": 45.0, "ウ": 225.0, "エ": 315.0}


def p4_answers() -> dict:
    """練習問題4 金星の観察。夕方・西・半月の金星。"""
    info = {k: venus_info(PHI_EARTH_BOTTOM, v) for k, v in P4_OPTIONS.items()}
    # 条件: よいの明星(elong>0)で、拡大図が半月(frac≈0.5)
    ok = [k for k, v in info.items() if v["elong"] > 0 and v["visible"] and abs(v["frac"] - 0.5) < 0.05]
    assert len(ok) == 1
    return dict(info=info, choice4=ok[0], motion=diurnal_motion_choice(A.LAT_JAPAN, 0.0, 45.0),
                reason1="太陽の光を反射している", reason2="地球が自転しているから")


def diurnal_motion_choice(lat: float, dec: float, H_deg: float, dH: float = 1.0) -> str:
    """西の空の天体が動く向き（南を向いた画面で: 右=西、上=天頂）。a=左上, d=右上, b=左下, c=右下。
    画面座標 (sx, sy) = (−東, 上) の微小変化から選ぶ。"""
    e0, n0, u0 = A.enu(lat, dec, H_deg)
    e1, n1, u1 = A.enu(lat, dec, H_deg + dH)
    sx, sy = -(e1 - e0), (u1 - u0)
    if sy > 0:
        return "d" if sx > 0 else "a"
    return "c" if sx > 0 else "b"


# 練習問題5（p203）図: 地球は下 φ=270°（公転は反時計回り）。金星の位置（図の画素から読み取った角）
P5_VENUS_PHI = {"A": 140.0, "B": 220.0, "C": 270.0, "D": 283.0, "E": 320.0, "F": 40.0, "G": 90.0}


def p5_answers() -> dict:
    info = {k: venus_info(PHI_EARTH_BOTTOM, v) for k, v in P5_VENUS_PHI.items()}
    shape_options = {"ア": ("crescent", "R"), "イ": ("crescent", "L"), "ウ": ("gibbous", "R"), "エ": ("gibbous", "L")}
    def pick(k):
        for s, (kind, side) in shape_options.items():
            if kind == info[k]["kind"] and side == info[k]["side"]:
                return s
    star_when = {("明け方", "東"): "ア", ("夕方", "東"): "イ", ("明け方", "西"): "ウ", ("夕方", "西"): "エ"}
    ch1 = star_when[(info["A"]["when"], info["A"]["direction"])]
    morning = [k for k in "ABCDEFG" if info[k]["visible"] and info[k]["elong"] < 0]
    return dict(info=info, choice1=ch1, morning=morning, shape_A=pick("A"), shape_D=pick("D"),
                bigger="D", dist_A=info["A"]["dist"], dist_D=info["D"]["dist"],
                size_ratio=info["D"]["size"] / info["A"]["size"], hidden="C")


# =====================================================================
# 4. 課題31 最大離角・形と大きさの推定
# =====================================================================
K31_Q1 = dict(phiA=166.0, phiB=202.0, phi_a=100.0, phi_b=None)   # b は接線の点（下で決める）


def k31_q1() -> dict:
    """課題31 問1。地球 A(φ=166°)→B(202°)、金星 a(100°)→b。b は B から引いた接線の点（最大離角）。
    数十日後: 地球は 36°（≒36.5日）、金星は 58.1°（≒36.3日）。公転周期の比 224.7/365.25 と一致することを検算。"""
    phiA, phiB, phi_a = K31_Q1["phiA"], K31_Q1["phiB"], K31_Q1["phi_a"]
    phi_b = venus_tangent_phi(phiB, east=True)
    ia = venus_info(phiA, phi_a)
    ib = venus_info(phiB, phi_b)
    shapes = {"ア": ("crescent", "R"), "イ": ("half", "R"), "ウ": ("gibbous", "R"), "エ": ("gibbous", "L"),
              "オ": ("half", "L"), "カ": ("crescent", "L")}
    def pick(i):
        for s, (kind, side) in shapes.items():
            if kind == i["kind"] and side == i["side"]:
                return s
    days_earth = (phiB - phiA) / 360.0 * 365.25
    days_venus = (phi_b - phi_a) / 360.0 * 224.7
    return dict(phi_b=phi_b, a=ia, b=ib, choice_a=pick(ia), choice_b=pick(ib),
                bigger="b" if ib["size"] > ia["size"] else "a", days_earth=days_earth, days_venus=days_venus)


MERCURY_A_FIG = 0.5                     # 図の水星の軌道半径（地球=1）。図から 113px/227px ≒ 0.5
PHI_MERCURY_FIG = 332.0                 # 図の水星の位置角（地球は下 270°）


def k31_q2() -> dict:
    """課題31 問2。水星は 離角が最大の位置（接線＝半月）。地球の下(270°)、水星は 332°（太陽の西側＝明け方・東）。
    木星は水星と同じ向き。外惑星は太陽−惑星−地球の角（位相角）が小さい → ほぼ満ちて見える。"""
    E = A.earth_position(PHI_EARTH_BOTTOM, 1.0)
    M = A.earth_position(PHI_MERCURY_FIG, MERCURY_A_FIG)
    SM, ME = -M, E - M
    cos_i = float(SM @ ME / (np_norm(SM) * np_norm(ME)))
    i = r2d(math.acos(cos_i))
    frac_m = (1 + cos_i) / 2
    # 太陽の東(+)/西(−)
    em = E_to_elong(E, M)
    jup_a = 5.2
    i_max = r2d(math.asin(1.0 / jup_a))
    return dict(mercury_phase_angle=i, mercury_frac=frac_m, mercury_elong=em,
                mercury_star="明けの明星型（太陽の西）" if em < 0 else "よいの明星型（太陽の東）",
                tangent_check=math.sin(d2r(abs(em))) , jup_max_phase_angle=i_max,
                jup_min_frac=(1 + math.cos(d2r(i_max))) / 2, choice_mercury="ウ", choice_jupiter="オ")


def np_norm(v):
    return math.sqrt(float(v[0]) ** 2 + float(v[1]) ** 2 + float(v[2]) ** 2)


def E_to_elong(E, V) -> float:
    """地球位置 E から見た天体 V の離角[°]（東が正）。A.venus_state と同じ定義（黄経差）。"""
    ev, es = V - E, -E
    lam_v = r2d(math.atan2(-ev[1], -ev[0])) % 360
    lam_s = r2d(math.atan2(-es[1], -es[0])) % 360
    return (lam_v - lam_s + 180) % 360 - 180


# =====================================================================
# 5. 課題32 距離の比と直径の比（Fraction で厳密に）
# =====================================================================
def k32_q3() -> dict:
    """問3。太陽の直径 = 月の400倍で、同じ大きさに見える → 距離も400倍。 月までの距離 = 1.5億 km ÷ 400。"""
    sun_km = Fr(150_000_000)
    moon_km = sun_km / 400
    return dict(moon_km=moon_km, moon_man_km=moon_km / 10_000, ratio=Fr(400))


def k32_q4() -> dict:
    """問4。a=地球–太陽 = 15000万km、b=地球–金星 = 15000−10800 = 4200万km。
    太陽と同じ大きさに見えると仮定した金星の直径 d = c × b/a。実際の金星は その 1/33。
    よって  実際の太陽 ÷ 実際の金星 = 33 × a/b = 33×15000/4200 = 117.857… ≒ 118 倍。"""
    a = Fr(15000)
    venus_sun = Fr(10800)
    b = a - venus_sun
    d_over_c = b / a
    real_ratio = 33 / d_over_c
    return dict(a=a, b=b, d_over_c=d_over_c, ratio=real_ratio, ratio_float=float(real_ratio),
                answer=int(round(float(real_ratio))))


# =====================================================================
# 6. 課題33 公転周期から角度・位置
# =====================================================================
VENUS_PERIOD = Fr(62, 100)


def k33_steps() -> dict:
    """課題33 解説 ①②③ と 問5。"""
    x = 1 / VENUS_PERIOD                         # 1年に何周するか
    ang1 = 360 * x                               # 1年で公転する角度
    ang1_int = round(float(ang1))                # 581°
    rest = ang1_int - 360                        # 221°
    venus_m = Fr(ang1_int, 12)                   # 581÷12 = 48.4…
    venus_m_int = round(float(venus_m))          # 48
    earth_m = Fr(360, 12)                        # 30
    diff = venus_m_int - int(earth_m)            # 18
    earth_in_venus_year = 360 * VENUS_PERIOD     # 223.2
    return dict(x=x, x_float=float(x), x_round=round(float(x), 1), ang1=ang1, ang1_float=float(ang1), ang1_int=ang1_int,
                rest=rest, venus_m=venus_m, venus_m_int=venus_m_int, earth_m=int(earth_m), diff=diff,
                earth_ang=earth_in_venus_year, earth_ang_int=round(float(earth_in_venus_year)))


def k33_q5() -> dict:
    """問5。図1は半月（最大離角に近い）の金星。1か月後は 金星が地球より 18°先へ進み、地球に近づく
    → 欠け方が大きく、大きく見える。まだ日没直後に見える（離角が40°台）→ ウ。
    厳密計算: 開始＝最大離角（東）。30日後の金星 info を計算する。"""
    phiE0 = 0.0
    phiV0 = venus_tangent_phi(phiE0, east=True)
    dE = 360.0 * 30.0 / 365.25
    dV = 360.0 * 30.0 / (float(VENUS_PERIOD) * 365.25)
    i0 = venus_info(phiE0, phiV0)
    i1 = venus_info(phiE0 + dE, phiV0 + dV)
    # 教科書の丸め（30°と48°）でも同じ結論か
    i1_book = venus_info(phiE0 + 30.0, phiV0 + 48.0)
    choice = "ウ" if (i1["kind"] == "crescent" and i1["size"] > i0["size"] and i1["elong"] > 0) else "?"
    return dict(i0=i0, i1=i1, i1_book=i1_book, dE=dE, dV=dV, choice=choice,
                size_ratio=i1["size"] / i0["size"])


# =====================================================================
# 7. 太陽・太陽系
# =====================================================================
SUN_BASIC = {
    "1-1": "恒星", "1-2": "気体", "1-3": "内部", "1-4": ("プロミネンス（紅炎）", "黒点"), "1-5": "A",
}
SOLAR_BASIC = {
    "2-1": "太陽系", "2-2": "惑星", "2-3": "水星", "2-4": "小惑星", "2-5": "すい星", "2-6": "衛星",
    "2-7": "太陽系外縁天体", "2-8": "長くなる", "2-9": "地球型惑星", "2-10": "木星型惑星",
    "2-11": "木星型惑星", "2-12": "水",
}
# 温度（補った知識。教科書の標準値）
SUN_TEMP_C = dict(core=16_000_000, surface=6000, sunspot=4000, prominence=10_000, corona=1_000_000)

# 惑星の基本データ（補った知識。標準値）: 名前, 軌道半径[AU], 公転周期[年], 赤道半径(地球=1), 分類
PLANETS = [
    ("水星", 0.39, 0.24, 0.38, "地球型"), ("金星", 0.72, 0.62, 0.95, "地球型"),
    ("地球", 1.00, 1.00, 1.00, "地球型"), ("火星", 1.52, 1.88, 0.53, "地球型"),
    ("木星", 5.20, 11.86, 11.2, "木星型"), ("土星", 9.54, 29.46, 9.45, "木星型"),
    ("天王星", 19.19, 84.0, 4.01, "木星型"), ("海王星", 30.07, 164.8, 3.88, "木星型"),
]


def period_monotone_with_distance() -> bool:
    """問(8): 太陽から遠い惑星ほど公転周期は長い（軌道半径の順と周期の順が一致）。"""
    a = [p[1] for p in PLANETS]
    T = [p[2] for p in PLANETS]
    return a == sorted(a) and T == sorted(T)


def kepler_check(tol: float = 0.05) -> bool:
    """検算: T² ∝ a³（T[年], a[AU]）。各惑星で T²/a³ ≒ 1。"""
    return all(abs(p[2] ** 2 / p[1] ** 3 - 1) < tol for p in PLANETS)


# 練習問題1（p209）
def sun_p1() -> dict:
    return dict(temp=6000, A="コロナ", B="プロミネンス（紅炎）",
                reason="まわりより温度が低い（約4000℃）から")


def sun_p2() -> dict:
    return dict(c2="イ", c3="ア", reason4="太陽が球形である")


# 練習問題2(2)(3) の選択肢: ア 太陽が自転 / イ 地球が自転 / ウ 太陽が公転 / エ 地球が公転
SUN_P2_CHOICES = {"ア": "太陽が自転しているため", "イ": "地球が自転しているため",
                  "ウ": "太陽が公転しているため", "エ": "地球が公転しているため"}


# 練習問題3: 太陽の像が自分の直径だけ動く時間は2分。地球は 360°/24h = 15°/h。
def earth_rotation_deg(minutes: float) -> float:
    return 15.0 * minutes / 60.0


def sun_p3() -> dict:
    deg = Fr(360, 24 * 60) * 2                    # 2分 → 0.5°
    return dict(a1="恒星", a2="西", a3_1="イ", a3_2=deg, a3_2_float=float(deg),
                sun_angular_diameter_deg=0.53)


# 太陽の黒点: 球面上の点を見かけの位置へ（正射影）。lon: 中央子午線からの経度[°]（西へ進むほど増える）
def sunspot_xy(lat_deg: float, lon_deg: float) -> tuple[float, float, float]:
    """黒点の見かけの位置 (x西向き, y北向き, 奥行き) 、単位は太陽の半径。 x=cos(lat) sin(lon), y=sin(lat), z=cos(lat)cos(lon)。
    周辺(|lon|→90°)では 円盤の縁に近づき 横に細くつぶれる（幅の倍率 = z）。"""
    la, lo = d2r(lat_deg), d2r(lon_deg)
    return (math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo))


SUN_ROTATION_DAYS = 27.0                  # 目安（見かけの自転周期。補った知識）
SUN_ROTATION_DEG_PER_DAY = 360.0 / SUN_ROTATION_DAYS


def fig2_E() -> dict:
    """図2（練習問題1）の記号 → その形になる月の離角 E。ELONG_P1 の8か所から形で引く。"""
    return {k: next(E for E in ELONG_P1.values() if glyph_symbol(E) == k) for k in FIG2_P1}


# =====================================================================
# 基本演習 2〜4（p200）の答え（資料の答え欄は空。中3標準の知識）
# =====================================================================
ECLIPSE_BASIC = {"2-1": "日食", "2-2": "月食", "2-3": "B", "2-4": "満月", "2-5": "金環日食",
                 "2-3-E": 0.0, "2-4-E": 180.0}
VENUS_BASIC = {"3-1": "明けの明星", "3-2": "よいの明星", "3-3": "欠け方は大きくなる", "4-1": "内惑星", "4-2": "外惑星", "4-3": "外惑星",
               "w1": "太陽・月・地球の順に一直線に並び、月が太陽をかくすとき",
               "w2": "金星は地球より内側を公転していて、太陽と反対の方向に来ないから"}


def basic2_geometry_check() -> dict:
    """基本演習2(3)(4): 図は 太陽が右。A は左（太陽の反対＝満月側）、B は右（太陽側＝新月）。日食が起こるのは月が太陽側 B（E=0°）、
    月食は太陽の反対側 E=180°。"""
    return dict(solar_E=ECLIPSE_BASIC["2-3-E"], lunar_E=ECLIPSE_BASIC["2-4-E"],
                solar_name=A.moon_phase_name(0.0), lunar_name=A.moon_phase_name(180.0))


# =====================================================================
# 課題31 の解説図（p204 上）: 地球は下(270°)。A=接点、B=Aより遠い、C=Aより近い、D=太陽の向こう側（地球・太陽を結ぶ直線上）
# =====================================================================
BOOK_MAX_ELONG = 47            # 資料の「最大離角（約47°）」。計算値は asin(0.72)=46.05°（金星の離心率で 45〜47.8° の間を動くので矛盾しない）
K31_METHOD_PHI = {"A": venus_tangent_phi(270.0, east=True), "B": 165.0, "C": 250.0, "D": 90.0}


def k31_method() -> dict:
    """課題31 解説: A（接点）は最大離角で半月。B は A より遠く欠けが小さい・小さく見える。C は A より近く欠けが大きい・大きく見える。
    D は地球・太陽と一直線で（外合）見えない。各位置の情報を計算して関係を検算する。"""
    info = {k: venus_info(270.0, phi) for k, phi in K31_METHOD_PHI.items()}
    A_, B_, C_, D_ = (info[k] for k in "ABCD")
    ok = (abs(A_["frac"] - 0.5) < 0.02 and B_["dist"] > A_["dist"] > C_["dist"] and B_["frac"] > 0.5 > C_["frac"]
          and B_["size"] < A_["size"] < C_["size"] and not D_["visible"])
    return dict(info=info, ok=ok, max_elong=asin_deg(A.VENUS_A), book_max_elong=BOOK_MAX_ELONG)


def asin_deg(x: float) -> float:
    return r2d(math.asin(x))
