"""天体の問題解説（問題集 p184–197）の答えと、図を描くための数値。シーンに数値を手打ちしない。

■ 黄道12星座の「リング図」の約束（資料の図は図ごとに並び・向きが違うので、各図を読み取って arrangement で与える）
    ページ上の角度 θ[°] は +x（右）から反時計回りに測る。太陽は中心。地球は公転軌道上の θe にいる。
    資料のどの図も、黄道12星座は **反時計回りに おひつじ→おうし→ふたご→かに→しし→おとめ→てんびん→さそり→いて→やぎ→みずがめ→うお**
    の順（＝太陽が星座の間を西から東へ動く向き）に30°ずつ並んでいる（全図で確認済み）。公転も反時計回り。
    導出:
      太陽の見える方向      θ_sun   = θe + 180°                      （地球から見て太陽は中心の向き）
      真夜中に南中する方向    θ_south(24時) = θe                      （太陽と反対側）
      時刻 t[時]（24=真夜中）θ_south(t) = θe + 15°·(t − 24)          （地球の自転は反時計回り。1時間に15°）
      東の方向 = θ_south + 90°、西の方向 = θ_south − 90°               （南を向くと東は左・西は右）
      1か月で地球は30°公転する（1年360°÷12）
    例: 課題28の図では おうし座 が真夜中に南中 → 2時間後(2時)は +30° のふたご座、2時間前(22時)は −30° のおひつじ座、
        夕方(18時)は −90° のみずがめ座（資料の吹き出しと一致。tests で確認）。

■ 星の日周運動・年周運動（同じ場所に見える星の位置の動き）
    同時刻の星の位置は 1か月で 30° 西へ（北の空では反時計回りに30°）、同じ日の星は 1時間で 15° 西へ。
    ずれの合計 = 30°×(月数) + 15°×(時間数)。位置が同じになる時刻のずれ = −2時間/月。

■ 太陽の南中高度（地球の断面図）
    地軸の北向き n=(sinε·s, cosε)（s=+1: 地軸が右に傾く）、太陽の向き = (σ, 0)（σ=+1: 太陽が右）。
    緯度φの観測点 X = cosφ·e + sinφ·n。ただし e は太陽側の赤道方向 = (σ·cosε, −s·σ·sinε)。
    南中高度 = 90° − ∠(X, 太陽の向き)。 検算: = 90° − φ + δ（δ は赤緯）。
"""
from __future__ import annotations
import math
from fractions import Fraction
from . import astro as A

# ---------------------------------------------------------------------------------------------- 基本定数
DEG_PER_HOUR = Fraction(15)            # 日周運動 15°/h
DEG_PER_MONTH = Fraction(30)           # 公転・年周運動 30°/月
EPS = A.EPS                            # 23.4°
EQ_DAY = {"春分": 80, "夏至": 172, "秋分": 266, "冬至": 356}   # 通算日（2月が28日の年）。3/21, 6/21, 9/23, 12/22

ZODIAC = ["おひつじ座", "おうし座", "ふたご座", "かに座", "しし座", "おとめ座",
          "てんびん座", "さそり座", "いて座", "やぎ座", "みずがめ座", "うお座"]      # 黄経の増える順
ABBR = {"おひつじ座": "Ari", "おうし座": "Tau", "ふたご座": "Gem", "かに座": "Cnc", "しし座": "Leo", "おとめ座": "Vir",
        "てんびん座": "Lib", "さそり座": "Sco", "いて座": "Sgr", "やぎ座": "Cap", "みずがめ座": "Aqr", "うお座": "Psc",
        "オリオン座": "Ori", "カシオペヤ座": "Cas"}


def norm(a: float) -> float:
    """角度を [0,360) に"""
    return float(a) % 360.0


def ring(first: str, angle: float, names=ZODIAC, step: float = 30.0) -> dict:
    """first を angle[°] に置き、反時計回りに step ずつ黄道順に並べた arrangement（名前→角度）。"""
    i0 = names.index(first)
    return {names[(i0 + k) % len(names)]: norm(angle + step * k) for k in range(len(names))}


# ---------------------------------------------------------------------------------------------- 各図の arrangement
# p184 基本演習②(5)：4星座。A(春)=90°, B(夏)=180°, C(秋)=270°, D(冬)=0°（図の位置）
ARR_184 = {"しし座": 90.0, "さそり座": 180.0, "みずがめ座": 270.0, "おうし座": 0.0}
EARTH_184 = {"A": 90.0, "B": 180.0, "C": 270.0, "D": 0.0}
SEASON_184 = {"A": "春", "B": "夏", "C": "秋", "D": "冬"}
# p185 練習3：A=180°（左）, B=0°（右）
ARR_185 = {"いて座": 90.0, "おとめ座": 0.0, "ふたご座": 270.0, "うお座": 180.0}
EARTH_185 = {"A": 180.0, "B": 0.0}
# p186 練習5：円筒図。かに座が奥の中央(90°)。D(冬)=30°, A(春)=120°, B(夏)=210°, C(秋)=300°
ARR_186 = ring("かに座", 90.0)
EARTH_186 = {"A": 120.0, "B": 210.0, "C": 300.0, "D": 30.0}
SEASON_186 = {"A": "春", "B": "夏", "C": "秋", "D": "冬"}
# p187 練習6：図1。いて座が上(90°)。P=240°（おうし座側）, Q=0°（おとめ座側）
ARR_187 = ring("いて座", 90.0)
EARTH_187 = {"P": 240.0, "Q": 0.0}
# p189 課題28 の説明図：おうし座が上(90°)、地球は中心
ARR_189_28 = ring("おうし座", 90.0)
# p189 問4：おとめ座が奥の中央(90°)。A=90°, B=180°, C=270°, D=0°
ARR_189_4 = ring("おとめ座", 90.0)
EARTH_189_4 = {"A": 90.0, "B": 180.0, "C": 270.0, "D": 0.0}
# p189 問5：しし座が左端(180°)。a=180°, b=90°（右端 0°=みずがめ座、一部だけ描かれる）
ARR_189_5 = {"しし座": 180.0, "かに座": 150.0, "ふたご座": 120.0, "おうし座": 90.0,
             "おひつじ座": 60.0, "うお座": 30.0, "みずがめ座": 0.0}
EARTH_189_5 = {"a": 180.0, "b": 90.0}


# ---------------------------------------------------------------------------------------------- リング図の規則
def sun_dir(theta_e: float) -> float:
    """地球から見た太陽の向き = θe + 180°"""
    return norm(theta_e + 180.0)


def south_dir(theta_e: float, t_hour: float) -> float:
    """時刻 t(24=真夜中) に真南（子午線）の向き = θe + 15°(t−24)"""
    return norm(theta_e + 15.0 * (t_hour - 24.0))


def east_dir(theta_south: float) -> float:
    return norm(theta_south + 90.0)


def west_dir(theta_south: float) -> float:
    return norm(theta_south - 90.0)


def const_at(arr: dict, angle: float) -> str:
    """angle の向きにある星座名（30°刻みの図なので一致する星座が必ず1つある）"""
    a = norm(angle)
    for n, th in arr.items():
        d = abs((norm(th) - a + 180.0) % 360.0 - 180.0)
        if d < 1e-6:
            return n
    raise KeyError(f"{angle}° に星座がない: {sorted(arr.values())}")


def sun_const(arr, theta_e):
    return const_at(arr, sun_dir(theta_e))


def south_const(arr, theta_e, t):
    return const_at(arr, south_dir(theta_e, t))


def east_const(arr, theta_e, t):
    return const_at(arr, east_dir(south_dir(theta_e, t)))


def west_const(arr, theta_e, t):
    return const_at(arr, west_dir(south_dir(theta_e, t)))


def earth_angle_for(arr, sun_in: str) -> float:
    """太陽が星座 sun_in の方向にあるときの地球の位置 θe = θ(sun_in) − 180°"""
    return norm(arr[sun_in] - 180.0)


def months_between(arr, c1: str, c2: str) -> int:
    """太陽が c1 から c2 の方向に来るまでの月数（反時計回り＝黄道順。1星座=1か月）"""
    d = (arr[c2] - arr[c1]) % 360.0
    return int(round(d / 30.0))


# ---------------------------------------------------------------------------------------------- 星の位置の動き
def west_offset_deg(months: float = 0, hours: float = 0) -> float:
    """同じ星が、基準（いまの時刻）より何°西にあるか = 30°×月数 + 15°×時間数（過去・未来は負）"""
    return float(DEG_PER_MONTH * Fraction(months) + DEG_PER_HOUR * Fraction(hours))


def hours_shift_to_same_place(months: float) -> float:
    """月数がずれたとき、同じ位置に見える時刻のずれ[時間] = −30×月/15 = −2×月"""
    return float(-DEG_PER_MONTH * Fraction(months) / DEG_PER_HOUR)


def sky_ccw_angle(psi0: float, months: float = 0, hours: float = 0) -> float:
    """北の空：北極星まわりの位置角 ψ（北から反時計回り[°]）。時間が進むと反時計回りに増える。"""
    return psi0 + west_offset_deg(months, hours)


# --- p184 基本演習 ---
def p184_1() -> dict:
    return {"1": "同じ（北極側から見てどちらも反時計回り）", "2": (360, 360 / 365, 30), "3": ("公転", "東", "西"),
            "4": "年周運動", "5": (30, 1), "8": (30, 15, 2)}


# 図の読み取り（北極星から見て、真上=A を0°とし時計回りに測る）: X=+30°, B=−60°(10時の向き), C=+120°(4時の向き)
BD_CW = {"A": 0.0, "X": 30.0, "B": -60.0, "C": 120.0}
BD_X_MONTH = 4


def p184_1_6() -> dict:
    """北斗七星（北の空）は同時刻に1か月で30°反時計回りに動く。図の Xは4月、A は X から反時計回りに30°。"""
    ccw = {k: -v for k, v in BD_CW.items()}            # 反時計回りを正に
    month = {k: BD_X_MONTH + (ccw[k] - ccw["X"]) / 30.0 for k in ccw}
    return {"A_is": "1か月後" if month["A"] > BD_X_MONTH else "1か月前",
            "month": {k: int(round(v)) % 12 or 12 for k, v in month.items()}}


MIDNIGHT_SEASON = {"オリオン座": "冬", "ペガスス座": "秋", "しし座": "春", "さそり座": "夏"}


def p184_2() -> dict:
    return {"1": "西から東", "2": "黄道", "3": "黄道12星座", "4": "公転",
            "5": {k: sun_const(ARR_184, EARTH_184[k]) for k in ("A", "D")}}


# --- p185 練習 ---
def p185_1() -> dict:
    """オリオン座（南の空）：21時の位置を基準に、1か月後の21時は西へ30°、1か月前の23時は +30°(東にずれ)−30°(2時間分西へ)=0。"""
    d1 = west_offset_deg(months=1, hours=0)
    d2 = west_offset_deg(months=-1, hours=2)
    pick = lambda d: "ウ(Bの付近)" if d >= 29.9 else ("ア(Aの付近)" if d <= -29.9 else "イ(図と同じ位置)")
    return {"1_1": pick(d1), "1_2": pick(d2), "d1": d1, "d2": d2,
            "2_1": "ア 早く", "2_2": "ア 東から西"}


# 北の空の図(練習2)：北極星から見た、北(上)=0°から時計回りの位置角。破線は30°ごと a=0, b=30, c=60, (90), d=120, e=150, f=180
RAYS_CW = {"a": 0, "b": 30, "c": 60, "d": 120, "e": 150, "f": 180}
CAS_CW_NOW = 90.0     # 22時のカシオペヤ座は右(東)の水平の破線（90°）の位置


def _ray_name(cw: float) -> str:
    cw = cw % 360
    for k, v in RAYS_CW.items():
        if abs(cw - v) < 1e-6:
            return k
    return f"({cw:.0f}°)"


def p185_2() -> dict:
    ccw0 = -CAS_CW_NOW
    # (1) 1か月後に同じ位置 → 月 +1 で +30°、時間 h で 15h → 0 になる h
    h1 = -(30.0 * 1) / 15.0
    # (2)① 1か月前の20時、② 2か月後の22時
    a1 = sky_ccw_angle(ccw0, months=-1, hours=20 - 22)
    a2 = sky_ccw_angle(ccw0, months=2, hours=0)
    return {"1": 22 + h1, "2_1": _ray_name(-a1), "2_2": _ray_name(-a2), "a1": a1, "a2": a2}


def p185_3() -> dict:
    A_, B_ = EARTH_185["A"], EARTH_185["B"]
    return {"1": {"東": const_at(ARR_185, east_dir(south_dir(A_, 24))),
                  "南": south_const(ARR_185, A_, 24),
                  "西": const_at(ARR_185, west_dir(south_dir(A_, 24)))},
            "2": {"夕方": south_const(ARR_185, B_, 18), "明け方": south_const(ARR_185, B_, 30)}}


# --- p186 練習4：西の空（日没後18時）の星座。やぎ座が12/20の位置に見える11/20の時刻 ---
def p186_4() -> dict:
    # 12/20 の18時は 11/20 の18時より 30° 東（星は月ごとに30°西へ）。11/20 に同じ位置まで来るには 30°÷15°=2時間後
    t = 18 + 30.0 / 15.0
    return {"1": "ウ 午後8時ごろ", "t": t, "2": ("西", "東", "黄道")}


def p186_5() -> dict:
    e = EARTH_186
    return {
        "1_1": south_const(ARR_186, e["A"], 24),
        "1_2": east_const(ARR_186, e["B"], 18),                     # 日の入り直後(18時ごろ)に真東
        "1_3": west_const(ARR_186, e["C"], 6),                      # 日の出直前(6時ごろ)に真西
        "2": next(k for k, th in e.items() if abs(south_dir(th, 18) - ARR_186["おうし座"]) < 1e-6),
        "3": "A",
        "4": sun_const(ARR_186, e["D"]),
        "5": _dir_name(ARR_186, e["B"], 24, ARR_186[south_const(ARR_186, e["A"], 24)]),
        "6": p186_5_6(),
    }


def _dir_name(arr, theta_e, t, star_angle) -> str:
    """時刻 t・地球 θe で、角度 star_angle にある星座が空のどの方角に見えるか（南/東/西/北）"""
    s = south_dir(theta_e, t)
    d = (star_angle - s + 180.0) % 360.0 - 180.0   # 南の向きからの角度
    for name, ang in (("南", 0), ("東", 90), ("北", 180), ("北", -180), ("西", -90)):
        if abs(d - ang) < 1e-6:
            return name
    return f"({d:.0f}°)"


def meridian_time_after_months(t0: float, months: float) -> float:
    """同じ星の南中時刻は 1か月に2時間早くなる。t0 の n か月後 = t0 − 2n（0〜24に直す）"""
    return (t0 + hours_shift_to_same_place(months)) % 24.0


def p186_5_6() -> float:
    """Cのとき明け方(6時)に南中した星座は3か月後いつごろ南中するか"""
    return meridian_time_after_months(6.0, 3)


# --- p187 練習6 ---
def p187_6() -> dict:
    a, p, q = ARR_187, EARTH_187["P"], EARTH_187["Q"]
    sun_at_P = sun_const(a, p)
    return {
        "2_2": ("イ"),                                   # 太陽の向きは 反時計回り(黄道順)＝Xの向き、西から東
        "3": sun_const(a, q),
        "4": const_at(a, sun_dir_opposite(a["おひつじ座"])),
        "5": months_between(a, "さそり座", "かに座"),
        "6": south_const(a, earth_angle_for(a, "うお座"), 18),
        "sun_at_P": sun_at_P,
    }


def sun_dir_opposite(theta_sun: float) -> float:
    """太陽が θ_sun の向きにあるとき、真夜中に南中する向き = θ_sun + 180°"""
    return norm(theta_sun + 180.0)


# --- p188–189 入試課題27・28 ---
def k27_1() -> dict:
    """a→b は 60°（1か月30°×2）= 4時間。3/15 に b にあったオリオン座は 2時間前に南中 → 18時ごろ"""
    return {"1": 60.0 / 15.0, "2": 20 - 30.0 / 15.0}


CAS_8 = ["上(21時)", "A", "B", "C", "D", "E", "F", "G"]   # 11/29 の北の空の8つの位置（反時計回りに45°=3時間ごと）
CAS_PSI = {n: 45.0 * i for i, n in enumerate(CAS_8)}


def _cas_name(psi: float) -> str:
    psi = psi % 360
    for n, v in CAS_PSI.items():
        if abs(psi - v) < 1e-6:
            return n
    return f"({psi:.0f}°)"


def k27_2() -> dict:
    t1 = 21 + (CAS_PSI["G"] - 360.0) / 15.0               # G は −45°（時計回りに45°）→ 3時間前
    psi = sky_ccw_angle(0.0, months=3, hours=24 - 21)        # 2/28 の0時: 3か月後・3時間後
    return {"1": t1, "2": _cas_name(psi)}


# 課題27 問3: 南の空 A〜E は 2時間ごと(30°)：A=−60° … E=+60°（C が南中）
ORI_POS = {"A": -60.0, "B": -30.0, "C": 0.0, "D": 30.0, "E": 60.0}


def _ori_name(off: float) -> str:
    for n, v in ORI_POS.items():
        if abs(off - v) < 1e-6:
            return n
    return f"({off:.0f}°)"


def k27_3() -> dict:
    """12/10 の20時が A（−60°）。 (1) 2月10日18時: 2か月後・2時間前"""
    off = ORI_POS["A"] + west_offset_deg(months=2, hours=18 - 20)
    m_E = (ORI_POS["E"] - ORI_POS["A"]) / 30.0              # 20時に E に見える → 120°ぶん
    m_W = (90.0 - ORI_POS["C"]) / 30.0                      # 0時（C=南中）に真西(+90°)に沈む → 90°ぶん
    return {"1": _ori_name(off), "off": off, "2_1": m_E, "2_2": m_W}


def k28_midnight_table() -> dict:
    """課題28 の吹き出し：おうし座が真夜中に南中 → 2時 / 22時 / 夕方(18時) に南中する星座"""
    e = ARR_189_28["おうし座"]
    return {t: south_const(ARR_189_28, e, t) for t in (26, 24, 22, 18)}


def k28_4() -> dict:
    e, a = EARTH_189_4, ARR_189_4
    return {
        "1": south_const(a, e["A"], 26),
        "2": south_const(a, e["B"], 22),
        "3": south_const(a, earth_angle_for(a, "おとめ座"), 28),
        "4": west_const(a, e["D"], 22),
    }


def k28_5() -> dict:
    e, a = EARTH_189_5, ARR_189_5
    return {"1": south_const(a, e["a"], 22), "2": west_const(a, e["b"], 28)}


# ---------------------------------------------------------------------------------------------- 太陽の動き（p190–197）
def dec_at_month_offset(months_after_equinox: float) -> float:
    """春分の λ=0 から months か月後の太陽の赤緯（sinδ = sinε·sinλ、λ=30°×月）"""
    return A.declination(30.0 * months_after_equinox)


def p192_1() -> dict:
    """図の A,B,C: 南中高度の低い順に 冬至・春秋分・夏至"""
    lat = 36.0
    alts = {"A": A.culmination_altitude(lat, -A.EPS), "B": A.culmination_altitude(lat, 0.0),
            "C": A.culmination_altitude(lat, A.EPS)}
    order = sorted(alts, key=alts.get)
    season = {order[0]: "冬至", order[1]: "春分・秋分", order[2]: "夏至"}
    return {"alts": alts, "season": season, "highest": order[-1], "longest_night": order[0],
            "daylen": {k: A.day_length(lat, d) for k, d in (("冬至", -A.EPS), ("春分・秋分", 0), ("夏至", A.EPS))}}


EARTH_192 = {"春分": "B", "夏至": "A", "秋分": "D", "冬至": "C"}      # p192 基本演習②(3)：公転順は B→A→D→C
EARTH_194_3 = {"春分": "A", "夏至": "B", "秋分": "C", "冬至": "D"}    # p194 練習3：A→B→C→D（反時計回り）
EARTH_193_2 = {"夏至": "A", "秋分": "B", "冬至": "C", "春分": "D"}    # p193 練習2：A→B→C→D（反時計回り）
EARTH_197_1 = {"春分": "D", "夏至": "A", "秋分": "B", "冬至": "C"}    # 課題29 問1：D→A→B→C
LAT_SENDAI, LAT_NAHA = 38.3, 26.2


def p193_1() -> dict:
    """透明半球（観測1=春分、観測2=約1か月後）"""
    lat = 36.0
    dec2 = dec_at_month_offset(1.0)
    return {"season": "春分", "dec2": dec2,
            "noon1": A.culmination_altitude(lat, 0.0), "noon2": A.culmination_altitude(lat, dec2),
            "sunrise_az1": A.sunrise_azimuth(lat, 0.0), "sunrise_az2": A.sunrise_azimuth(lat, dec2),
            "most_north_after_months": 3,                     # 夏至は春分の3か月後
            "sunrise_az_summer": A.sunrise_azimuth(lat, A.EPS)}


# グラフ(p193 練習2)：横軸は 2月〜翌1月。p=2〜4月, q=5〜7月, r=8〜10月, s=11〜1月（図の区切りの読み取り）
PERIOD_MONTHS = {"p": (2, 3, 4), "q": (5, 6, 7), "r": (8, 9, 10), "s": (11, 12, 1)}
MONTH_DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def month_to_doy(month: int, day: int = 1) -> int:
    return sum(MONTH_DAYS[: month - 1]) + day


def period_of_doy(doy: int) -> str:
    # doy → 月
    m, d = 1, doy
    while d > MONTH_DAYS[m - 1]:
        d -= MONTH_DAYS[m - 1]
        m += 1
    for k, ms in PERIOD_MONTHS.items():
        if m in ms:
            return k
    raise ValueError(m)


def sun_dec_doy(doy: int) -> float:
    """通日 doy の太陽の赤緯[°]（春分=80日 を λ=0 とする簡易モデル。1日≒0.9856°）"""
    lam = (doy - EQ_DAY["春分"]) * 360.0 / 365.0
    return A.declination(lam)


def p193_2() -> dict:
    """(1)自転 公転 (2)冬至=C (3)Bは秋分→rの期間 (4)真東より北寄りから昇る日だけ→q"""
    in_B = period_of_doy(EQ_DAY["秋分"])
    only = []
    for k, ms in PERIOD_MONTHS.items():
        days = []
        for m in ms:
            days += list(range(month_to_doy(m), month_to_doy(m) + MONTH_DAYS[m - 1]))
        if all(sun_dec_doy(d) > 0 for d in days):
            only.append(k)
    lowest = min(EARTH_193_2, key=lambda s: A.culmination_altitude(36.0, A.declination({"夏至": 90, "秋分": 180, "冬至": 270, "春分": 0}[s])))
    return {"2": EARTH_193_2[lowest], "3": in_B, "4": only[0], "only": only}


def sunset_motion(lat: float, dec: float) -> dict:
    """日の入りの位置（方位）と、そのときの太陽の動く向き。
    方位が 270°(西) より大きい → 北寄り。方位角が増える向きに動く → 北へ（「下へ・右（北）へ」）。"""
    H0 = A.hour_angle_rise(lat, dec)
    az0 = A.azimuth(lat, dec, H0)
    az1 = A.azimuth(lat, dec, H0 + 0.5)
    pos = "北寄り" if az0 > 270.0 + 1e-6 else ("南寄り" if az0 < 270.0 - 1e-6 else "真西")
    return {"az": az0, "pos": pos, "d_az": az1 - az0}


def p194_3() -> dict:
    s = sunset_motion(36.0, A.EPS)
    letters = {"南寄り": "abc", "真西": "def", "北寄り": "ghi"}[s["pos"]]
    pick = letters[0] if s["d_az"] > 0 else letters[2]     # a,d,g: 北へ(下向き右) / c,f,i: 南へ
    return {"3": pick, "sunset": s, "4": ("南", "遅く"), "1": "春分", "2": "D"}


def earth_section_geometry(lat: float, tilt_dir: int, sun_side: int, eps: float = EPS) -> dict:
    """地球の断面図（公転面を水平に描く）。tilt_dir=+1 地軸の北が右に傾く、sun_side=+1 太陽が右。
    戻り値: n(北極方向), e(太陽側の赤道方向), X(観測点の方向), 南中高度[°]。モジュール docstring の導出式。"""
    ce, se = math.cos(math.radians(eps)), math.sin(math.radians(eps))
    n = (se * tilt_dir, ce)
    e = (sun_side * ce, -tilt_dir * sun_side * se)
    cl, sl = math.cos(math.radians(lat)), math.sin(math.radians(lat))
    X = (cl * e[0] + sl * n[0], cl * e[1] + sl * n[1])
    sun = (sun_side, 0.0)
    zen_ang = math.degrees(math.acos(max(-1, min(1, X[0] * sun[0] + X[1] * sun[1]))))
    return {"n": n, "e": e, "X": X, "culm": 90.0 - zen_ang, "zenith_angle": zen_ang}


def p194_4(lat: float = 36.0) -> dict:
    g = earth_section_geometry(lat, tilt_dir=+1, sun_side=-1)      # 冬至: 太陽が左、地軸は右に傾く
    f = EPS                                                          # f = 地軸と垂線の角
    e_ang = EPS                                                      # e = 公転面と赤道の角
    d_ang = lat
    c_ang = d_ang + e_ang                                            # c = 公転面とOXの角 = d+e
    a_ang = g["zenith_angle"]                                        # a = 天頂角 = c
    b_ang = g["culm"]                                                # b = 南中高度 = 90−a
    return {"f": f, "a": a_ang, "b": b_ang, "c": c_ang, "d": d_ang, "e": e_ang,
            "(1)": f, "(2)": ("b", "d"), "(3)": ("ア", "カ"), "(4)": "イ",
            "(5)": 90.0 - (d_ang + e_ang), "geom": g}


# 棒のかげ（p195）：冬至、北緯36°。表の時刻は図の読み取りで 南中=11時40分（かげの先が南北線を横切る時刻）
LOCAL_NOON_CLOCK = 11 + 40 / 60
FIG5_TIPS_READ = {"10:00": 580, "11:00": 740, "12:00": 880, "13:00": 1030, "14:00": 1245}   # 図2の点の縦位置(px)
FIG5_AXIS_Y = 830


def p195_noon_time() -> float:
    """図2の読み取り: 午前11時と午後0時の間、軸(y=830)を横切る位置を線形補間 → 約11時38分 ≒ 11時40分"""
    y11, y12 = FIG5_TIPS_READ["11:00"], FIG5_TIPS_READ["12:00"]
    return 11.0 + (FIG5_AXIS_Y - y11) / (y12 - y11)


def shadow_tip(dec: float, clock_hour: float, lat: float = 36.0, height: float = 1.0):
    """かげの先 (north, west)。clock_hour は時計の時刻、南中は LOCAL_NOON_CLOCK。None=日没後。"""
    H = (clock_hour - LOCAL_NOON_CLOCK) * 15.0
    xy = A.shadow_tip_xy(height, lat, dec, H)       # (東, 北)
    if xy is None:
        return None
    east, north = xy
    return (north, -east)


def shadow_trace(dec: float, lat: float = 36.0, hours=None):
    hours = hours or [10 + 0.5 * i for i in range(9)]
    return [(h, shadow_tip(dec, h, lat)) for h in hours]


def classify_trace(tr) -> str:
    """午前10時〜午後2時のかげの先の軌跡の形。north=北向きの距離。
    直線: 北向きの距離がほぼ一定。北にふくらむ(∩)/南にふくらむ(∪)。"""
    ns = [p[0] for _, p in tr]
    spread = max(ns) - min(ns)
    mid = ns[len(ns) // 2]
    if spread < 0.05 * abs(mid) + 1e-9:
        return "直線"
    ends = (ns[0] + ns[-1]) / 2
    return "北にふくらむ" if mid > ends else "南にふくらむ"


def p195() -> dict:
    lat = 36.0
    win, eq, sm = (shadow_trace(d, lat) for d in (-A.EPS, 0.0, A.EPS))
    # 冬至: 先端は南中で最も近く(北向きの距離が最小)、両端ほど北へ遠ざかる → 図2の曲線(「(」)
    return {"1": "イ ∠OBA",
            "2": "イ 午前11時40分",
            "noon_read": p195_noon_time(),
            "3": "最も短い",
            "4": {"春分": "ウ", "夏至": "ア"},
            "kinds": {"冬至": classify_trace(win), "春分": classify_trace(eq), "夏至": classify_trace(sm)},
            "5": "イ", "6": ("夏至", "南中高度が高い")}


def p196() -> dict:
    lat = 36.4
    return {"1": ("イ 夏至", "ウ 秋分"),
            "2_1": 90.0 - lat + A.EPS,
            "geom": earth_section_geometry(lat, tilt_dir=+1, sun_side=+1),
            "3": "イ", "4": ("変化しない", f"{90.0 - 36.0:.0f}°ずつ", 12.0),
            "equator_autumn": {"rise_az": A.sunrise_azimuth(0.0, 0.0), "culm": A.culmination_altitude(0.0, 0.0)},
            "obs1_sunrise_az": A.sunrise_azimuth(lat, A.EPS)}


def k29() -> dict:
    """仙台(38.3°N)と那覇(26.2°N)の昼の長さを比べる：赤緯 δ>0（春分〜秋分）のとき仙台が長い。"""
    phis = {"春分": 0.0, "夏至": 90.0, "秋分": 180.0, "冬至": 270.0}
    table = {s: (A.day_length(LAT_SENDAI, A.declination(p)), A.day_length(LAT_NAHA, A.declination(p))) for s, p in phis.items()}
    # 期間（D→A→B→C→D の順）の途中の赤緯で判定
    seq = [EARTH_197_1[s] for s in ("春分", "夏至", "秋分", "冬至")]    # ['D','A','B','C']
    longer = {}
    for i, (s0, s1) in enumerate((("春分", "夏至"), ("夏至", "秋分"), ("秋分", "冬至"), ("冬至", "春分"))):
        mid = (phis[s0] + (phis[s1] if s1 != "春分" else 360.0)) / 2
        d = A.declination(mid)
        longer[f"{EARTH_197_1[s0]}→{EARTH_197_1[s1]}"] = A.day_length(LAT_SENDAI, d) > A.day_length(LAT_NAHA, d)
    return {"table": table, "longer": longer, "answer": "エ D→Bの期間"}


def k30() -> dict:
    x = 90.0 - 60.0
    y = 90.0 - 15.0
    cul = {lat: A.culmination_altitude(lat, 0.0) for lat in (26, 35, 40)}
    return {"x": x, "y": y, "culm_equinox": cul,
            "overhead": {"春分・秋分": 0.0, "夏至": A.EPS, "冬至": -A.EPS},
            "mon2_1": "ウ", "mon2_2": "エ 赤道付近"}


# ---------------------------------------------------------------------------------------------- 監査用の一覧
def audit_rows() -> list[tuple]:
    """(問題, 式, 答え, 資料のページ)。docs/answers_audit_astro_x1.md はこれから出す。"""
    r = []
    r.append(("p184 基本① (2)", "360°÷365日, 360°÷12", "360°, 約1°/日, 約30°/月", "p184"))
    r.append(("p184 基本① (6)①", "XからAは反時計回りに30°＝1か月", "1か月後", "p184"))
    bd = p184_1_6()["month"]
    r.append(("p184 基本① (6)②", "B: Xから反時計回りに90°=3か月後, C: 時計回り90°=3か月前", f"B={bd['B']}月, C={bd['C']}月", "p184"))
    r.append(("p184 基本② (5)", "太陽の向き=θe+180°", f"A:{p184_2()['5']['A']}, D:{p184_2()['5']['D']}", "p184"))
    q = p185_1()
    r.append(("p185 練習1 (1)", "①+30°, ②−30°+30°=0°", f"①{q['1_1']} ②{q['1_2']}", "p185"))
    q = p185_2()
    r.append(("p185 練習2 (1)(2)", "22時−2時間, ①−60°ぶん西…", f"(1)約{q['1']:.0f}時 (2)①{q['2_1']} ②{q['2_2']}", "p185"))
    q = p185_3()
    r.append(("p185 練習3 (1)(2)", "south=θe+15(t−24)", f"(1){q['1']} (2){q['2']}", "p185"))
    q = p186_4()
    r.append(("p186 練習4 (1)", "30°÷15°/h=2時間 → 18時+2時間", "午後8時ごろ(ウ)", "p186"))
    q = p186_5()
    r.append(("p186 練習5 (1)", "A:真夜中の南=θA、B:18時の東=θB、C:6時の西=θC",
              f"①{q['1_1']} ②{q['1_2']} ③{q['1_3']}", "p186"))
    r.append(("p186 練習5 (2)(3)(4)", "18時の南=θe+270°=おうし座(30°)", f"(2){q['2']} (3){q['3']} (4)太陽が{q['4']}の方向", "p186"))
    r.append(("p186 練習5 (5)(6)", "3か月で90°西へ、6時−2×3時間", f"(5){q['5']} (6){p186_5_6():.0f}時", "p186"))
    q = p187_6()
    r.append(("p187 練習6 (3)-(6)", "Q=0°→太陽はうお座(180°)、おひつじ座の太陽→真夜中は210°+180°、さそり→かに=240°÷30°",
              f"(3){q['3']} (4){q['4']} (5){q['5']}か月 (6){q['6']}", "p187"))
    q = k27_1()
    r.append(("p188 課題27 問1", "60°÷15°/h, 20時−30°÷15°", f"(1){q['1']:.0f}時間 (2){q['2']:.0f}時", "p188"))
    q = k27_2()
    r.append(("p188 課題27 問2", "21時−45°÷15°, 3か月+3時間=90°+45°", f"(1){q['1']:.0f}時 (2){q['2']}", "p188"))
    q = k27_3()
    r.append(("p188 課題27 問3", "−60°+60°−30°, 120°÷30°, 90°÷30°", f"(1){q['1']} (2)①{q['2_1']:.0f}か月後 ②{q['2_2']:.0f}か月後", "p188"))
    q = k28_4()
    r.append(("p189 課題28 問4", "south=θe+15(t−24)", f"(1){q['1']} (2){q['2']} (3){q['3']} (4){q['4']}", "p189"))
    q = k28_5()
    r.append(("p189 課題28 問5", "south=θe+15(t−24)", f"(1){q['1']} (2){q['2']}", "p189"))
    q = p192_1()
    r.append(("p192 基本①(1)-(3)", "南中高度=90°−36°+δ", f"{q['alts']} → {q['season']}", "p192"))
    q = p193_1()
    r.append(("p193 練習1", "春分54°, 1か月後54°+11.5°", f"南中高度{q['noon2']:.1f}°, 夏至は3か月後", "p193"))
    q = p193_2()
    r.append(("p193 練習2 (3)(4)", "秋分=9/23→r、q(5〜7月)は全日δ>0", f"(3){q['3']} (4){q['4']}", "p193"))
    q = p194_3()
    r.append(("p194 練習3 (3)", "日の入り方位=%.1f°(>270°)→北寄り, 方位角は増える→北へ" % q["sunset"]["az"], f"{q['3']}", "p194"))
    q = p194_4()
    r.append(("p194 練習4", "b=90°−(d+e)=90°−(36°+23.4°)", f"b={q['b']:.1f}°, (5){q['(5)']:.1f}°", "p194"))
    q = p195()
    r.append(("p195 練習5", "図2の補間で南中", f"約{q['noon_read']:.2f}時=11時{(q['noon_read']-11)*60:.0f}分 → 11時40分", "p195"))
    q = p196()
    r.append(("p196 練習6 (2)①", "90°−36.4°+23.4°", f"{q['2_1']:.1f}°", "p196"))
    q = k29()
    r.append(("p197 課題29 問1", "δ>0のとき高緯度ほど昼が長い（春分〜秋分）", "エ D→B", "p197"))
    q = k30()
    r.append(("p197 課題30 問2", "90°−北緯", f"26°:{q['culm_equinox'][26]:.0f}°, 35°:{q['culm_equinox'][35]:.0f}°, 40°:{q['culm_equinox'][40]:.0f}°", "p197"))
    return r
