"""化学（理科1・1章 化学変化とイオン）の計算モデル。

シーンに出てくる数値・個数・答えは、すべてここの関数から出す（手打ち禁止）。
すべて fractions.Fraction で厳密に計算する。

【記号】 イオンの個数は「粒子モデルの個数」（水溶液1組＝H⁺1個＋Cl⁻1個 など）で数える。

導出の考え方
  中和     H⁺ + OH⁻ → H₂O （1個ずつ結びつく）
  水の数   生じる H₂O の数 ＝ 結びついた H⁺ の数 ＝ min(H⁺の数, OH⁻の数)
  性質     H⁺ > OH⁻ → 酸性（BTB 黄）、H⁺ = OH⁻ → 中性（緑）、H⁺ < OH⁻ → アルカリ性（青）
  比例     濃さが一定なら イオンの数 ∝ 体積、体積が一定なら イオンの数 ∝ 濃さ
"""
from __future__ import annotations
from fractions import Fraction as F

# ------------------------------------------------------------------ 色の判定
def btb_color(h, oh):
    """BTB 溶液の色。H⁺>OH⁻: 黄（酸性）、等しい: 緑（中性）、H⁺<OH⁻: 青（アルカリ性）。"""
    return "黄" if h > oh else ("緑" if h == oh else "青")


def nature(h, oh):
    """水溶液の性質（酸性／中性／アルカリ性）。"""
    return "酸性" if h > oh else ("中性" if h == oh else "アルカリ性")


# ------------------------------------------------------------------ 塩酸 + 水酸化ナトリウム
def mix_hcl_naoh(hcl, naoh):
    """塩酸 hcl 組（H⁺, Cl⁻）に NaOH を naoh 組（Na⁺, OH⁻）加えた直後のビーカー内の粒子数。

    H₂O ＝ min(hcl, naoh)。H⁺ ＝ hcl − H₂O、OH⁻ ＝ naoh − H₂O、Cl⁻ ＝ hcl、Na⁺ ＝ naoh。
    """
    w = min(hcl, naoh)
    return {"H+": hcl - w, "Cl-": hcl, "Na+": naoh, "OH-": naoh - w, "H2O": w}


def mix_hno3_koh(hno3, koh):
    """硝酸 hno3 組と KOH koh 組。H₂O ＝ min、塩 KNO₃ は水溶液中で K⁺・NO₃⁻ に電離したまま。"""
    w = min(hno3, koh)
    return {"H+": hno3 - w, "NO3-": hno3, "K+": koh, "OH-": koh - w, "H2O": w}


# ------------------------------------------------------------------ 硫酸 + 水酸化バリウム
def mix_h2so4_baoh2(a, b):
    """硫酸 a 組（2H⁺＋SO₄²⁻）に水酸化バリウム b 組（Ba²⁺＋2OH⁻）を混ぜたときの粒子数。

    H₂SO₄ → 2H⁺ + SO₄²⁻ 、 Ba(OH)₂ → Ba²⁺ + 2OH⁻
    BaSO₄（沈殿）＝ min(a, b) 個、H₂O ＝ 2 × min(a, b) 個（BaSO₄ 1個につき水2個）。
    H⁺ ＝ 2a − H₂O 、 OH⁻ ＝ 2b − H₂O 、 SO₄²⁻ ＝ a − BaSO₄ 、 Ba²⁺ ＝ b − BaSO₄。
    """
    s = min(a, b)
    w = 2 * s
    return {"H+": 2 * a - w, "SO4 2-": a - s, "Ba2+": b - s, "OH-": 2 * b - w, "H2O": w, "BaSO4": s}


# ------------------------------------------------------------------ 比例（体積・濃さ）
def scale_ions(n, volume_ratio=1, conc_ratio=1):
    """イオンの個数。n 個の水溶液を、体積 volume_ratio 倍・濃さ conc_ratio 倍にしたときの個数。

    濃さ一定なら体積に比例、体積一定なら濃さに比例 → n × volume_ratio × conc_ratio。
    """
    return F(n) * F(volume_ratio) * F(conc_ratio)


def neutral_volume(v_given, v_acid_ref, v_base_ref):
    """酸 v_acid_ref と塩基 v_base_ref がちょうど中和（濃さ一定）。酸 v_given を中和する塩基の体積。

    塩基 ＝ v_given × v_base_ref / v_acid_ref （体積比は一定）。
    """
    return F(v_given) * F(v_base_ref) / F(v_acid_ref)


def conc_ratio_from_neutral(v_base_a, v_base_b):
    """同じ体積の酸 A, B を中和する塩基の体積が v_base_a, v_base_b のとき、濃さの比 A:B ＝ v_base_a / v_base_b。"""
    return F(v_base_a) / F(v_base_b)


# ------------------------------------------------------------------ マグネシウム + 塩酸（課題4）
HCL_REF_CM3 = F(12)          # グラフの塩酸（資料 p63 課題4 問2）
MG_FULL_G = F(3, 10)         # 12 cm³ の塩酸とちょうど反応するマグネシウム（グラフの折れ点 0.30 g）
H2_FULL_CM3 = F(300)         # そのとき発生する水素（折れ点 300 cm³）
H2_PER_MG = H2_FULL_CM3 / MG_FULL_G      # = 1000 cm³/g（原点を通る直線の傾き）
H2_PER_HCL = H2_FULL_CM3 / HCL_REF_CM3   # = 25 cm³ 水素 / cm³ 塩酸（同じ濃さ）


def h2_volume(v_hcl, mg_g, conc=1):
    """発生する水素の体積 [cm³]。塩酸（濃さ conc 倍）v_hcl cm³、Mg mg_g g（金属が足りない／塩酸が足りない方で決まる）。

    H₂ ＝ min( 1000 × Mg[g] , 25 × conc × v_hcl[cm³] )  （Mg が少なければ Mg で、塩酸が少なければ塩酸で決まる）。
    """
    return min(H2_PER_MG * F(mg_g), H2_PER_HCL * F(conc) * F(v_hcl))


def hcl_for_mg(mg_g, conc=1):
    """Mg mg_g g がちょうど反応するのに必要な塩酸（濃さ conc 倍）の体積 [cm³] ＝ 12 × (mg_g / 0.30) / conc。"""
    return HCL_REF_CM3 * F(mg_g) / MG_FULL_G / F(conc)


# ------------------------------------------------------------------ 練習5（p69）P・Q・Mg
P69_P_CM3 = [F(1), F(2), F(3), F(4), F(5)]
P69_REMAIN_G = [F(0), F(2, 100), F(5, 100), F(8, 100), F(10, 100)]
P69_MG_G = F(1, 10)


def p69_analysis():
    """練習5 の表から、水溶液 Q（塩酸）5 cm³ を中和するのに必要な P（NaOH）の体積と、1 cm³ あたりの Mg 量を求める。

    P が増えるほど残る Mg が増える → P は H⁺ を打ち消すもの → P はアルカリ（NaOH）、Q は塩酸。
    Mg が使いきられていない B, C, D は 反応した Mg ＝ 0.10 − 残り：B 0.08, C 0.05, D 0.02。
    P が 1 cm³ 増えるごとに 0.03 g ずつ減る（0.08→0.05→0.02）。傾き k ＝ 0.03 g/cm³。
    反応した Mg ＝ k × (x − P)  （x は Q 5 cm³ を中和する P の体積）。D: 0.02 ＝ 0.03×(x−4) → x ＝ 14/3 cm³。
    """
    used = [P69_MG_G - r for r in P69_REMAIN_G]            # A は Mg が全部なくなる（used=0.10 は上限）
    k = (used[1] - used[3]) / (P69_P_CM3[3] - P69_P_CM3[1])  # B と D から
    x = P69_P_CM3[3] + used[3] / k
    return {"used": used, "k_g_per_cm3": k, "x_cm3": x}


def p69_remaining_A_after_second_mg():
    """試験管 A に Mg を 0.10 g さらに加えたあとに残る Mg。

    A の H⁺ が反応できる Mg の総量 ＝ k × (x − 1) ＝ 0.03 × 11/3 ＝ 0.11 g。最初の 0.10 g で使った分を引くと 0.01 g 分の H⁺ が残る。
    残る Mg ＝ 0.10 − 0.01 ＝ 0.09 g。
    """
    a = p69_analysis()
    cap = a["k_g_per_cm3"] * (a["x_cm3"] - P69_P_CM3[0])
    left_acid = cap - P69_MG_G
    return P69_MG_G - left_acid, cap, left_acid


# ------------------------------------------------------------------ 硫酸 + 水酸化バリウム（課題5）
K5_SLOPE = F(8, 50)          # 課題5 問1：5 cm³ あたり 0.8 g → 0.16 g/cm³
K5_PLATEAU = F(14, 5)        # 2.8 g（折れ点）


def k5_precip_mass(v_ba):
    """課題5 問1：硫酸 25 cm³ に Ba(OH)₂ 水溶液 v_ba cm³ を加えたときの BaSO₄ の質量 [g]。

    ＝ min(0.16 × v_ba, 2.8)。完全に中和する体積 ＝ 2.8 / 0.16 ＝ 17.5 cm³。
    """
    return min(K5_SLOPE * F(v_ba), K5_PLATEAU)


def k5_neutral_volume():
    return K5_PLATEAU / K5_SLOPE


def k5_ions_at(v_ba):
    """課題5 問1(1)：硫酸 25 cm³（＝ Ba(OH)₂ 17.5 cm³ と過不足なく中和）に Ba(OH)₂ v_ba cm³ を加えたときの粒子数。

    Ba(OH)₂ 1 cm³ ぶんを 1 組として数える。A 点（10 cm³）: H⁺ と SO₄²⁻ が残る。B 点（20 cm³）: Ba²⁺ と OH⁻ が余る。
    """
    return mix_h2so4_baoh2(k5_neutral_volume(), F(v_ba))


K5_Q2_V_H2SO4 = [F(3, 2), F(5, 2), F(7, 2), F(9, 2), F(11, 2)]
K5_Q2_MASS = [F(9, 10), F(3, 2), F(21, 10), F(12, 5), F(12, 5)]
K5_Q2_BA_CM3 = F(100)


def k5q2_analysis():
    """課題5 問2：Ba(OH)₂ 100 cm³ に硫酸を加える。A〜C は H₂SO₄ が全部反応 → 質量 ∝ 硫酸の体積（0.6 g/cm³）。
    D, E は Ba²⁺ が全部沈殿して 2.4 g で一定。ちょうど中和する硫酸の体積 ＝ 2.4 / 0.6 ＝ 4.0 cm³。
    """
    slope = K5_Q2_MASS[0] / K5_Q2_V_H2SO4[0]
    assert all(K5_Q2_MASS[i] == slope * K5_Q2_V_H2SO4[i] for i in range(3))
    vmax = K5_Q2_MASS[3] / slope
    return {"slope": slope, "v_neutral": vmax, "m_max": K5_Q2_MASS[3]}


def k5q2_water(i):
    """ビーカー i（0〜4＝A〜E）の中和でできた水分子の数を n（Ba²⁺ の数）の何倍かで返す。

    BaSO₄ ＝ n × min(v, 4)/4 、水 ＝ BaSO₄ の 2 倍。
    A: 3/4 n、B: 5/4 n、C: 7/4 n、D: 2 n、E: 2 n。
    """
    a = k5q2_analysis()
    return 2 * min(K5_Q2_V_H2SO4[i], a["v_neutral"]) / a["v_neutral"]


def k5q2_for_mass(target):
    """沈殿を target g にするのに最低限必要な Ba(OH)₂ と硫酸の体積。濃さは変えない。

    最大の質量は Ba²⁺（Ba(OH)₂ の体積）に比例する：100 cm³ → 2.4 g。
    Ba(OH)₂ ＝ 100 × target/2.4 、硫酸 ＝ 4.0 × target/2.4 。2.88 g なら 120 cm³ と 4.8 cm³。
    """
    a = k5q2_analysis()
    r = F(target) / a["m_max"]
    return K5_Q2_BA_CM3 * r, a["v_neutral"] * r


# ------------------------------------------------------------------ 課題6（p71）
def k6_ratio_q3():
    """課題6 問3：塩酸 A 10 cm³ は NaOH 10 cm³、塩酸 B 10 cm³ は NaOH 4 cm³ で中和 → 濃さ A/B ＝ 10/4 ＝ 2.5。"""
    return conc_ratio_from_neutral(10, 4)


K6_A = (F(5), F(10))      # 図：塩酸 A 5 cm³ ↔ NaOH 10 cm³
K6_B = (F(15), F(5))      # 図：塩酸 B 15 cm³ ↔ NaOH 5 cm³


def k6_naoh_for(v_hcl, which):
    """問4 の図から、塩酸 v_hcl を中和する NaOH の体積。A は傾き 2、B は傾き 1/3。"""
    a, b = K6_A if which == "A" else K6_B
    return neutral_volume(v_hcl, a, b)


def k6_conc_ratio_AB():
    """問4(2)：同じ体積の塩酸を中和する NaOH の体積比 ＝ 傾きの比 2 : 1/3 ＝ 6。"""
    return k6_naoh_for(1, "A") / k6_naoh_for(1, "B")


def k6_q4_3():
    """問4(3)：A 10 cm³ → 蒸留水で濃さ 1/2。A 10 cm³ は NaOH 20 cm³ で中和 → 濃さ 1/2 なら 10 cm³。"""
    return k6_naoh_for(10, "A") * F(1, 2)


def k6_q4_4():
    """問4(4)：塩酸 B 15 cm³ の H⁺ ＝ n → NaOH 5 cm³ の OH⁻ ＝ n → 3 cm³ の OH⁻ ＝ n × 3/5。"""
    return F(3) / k6_naoh_for(15, "B")


# ------------------------------------------------------------------ 問101 / 問105
def q101_neutral_naoh_for_hcl50():
    """問101⑬：NaOH 30 cm³ は 塩酸 20 cm³（B：緑）で中和 → 塩酸 50 cm³ には 30 × 50/20 ＝ 75 cm³。"""
    return neutral_volume(50, 20, 30)


def q101_d_add_naoh():
    """問101⑭⑮：D は塩酸 40 cm³ ＋ NaOH 30 cm³（酸性）。40 cm³ の塩酸には NaOH 60 cm³ 必要 → あと 30 cm³ の NaOH。"""
    return neutral_volume(40, 20, 30) - 30


Q105_NAOH = F(15)
Q105_HCL_NEUTRAL = F(10)       # D 液だけが緑色


def q105(naoh_cm3=15, conc=1):
    """問105：NaOH 15 cm³ ⇔ 塩酸 10 cm³（同じ濃さ）。NaOH 体積×濃さに比例。"""
    return neutral_volume(F(naoh_cm3) * F(conc), Q105_NAOH, Q105_HCL_NEUTRAL)


def q105_ions(v_hcl):
    """問105(4)：塩酸 v_hcl cm³ を加えたとき（H⁺, Cl⁻ の個数は「塩酸 1 cm³ あたり 1 とした相対値」、OH⁻ は NaOH 15 cm³ 分＝10）。"""
    v = F(v_hcl)
    oh0 = Q105_HCL_NEUTRAL
    return {"H+": max(v - oh0, 0), "Cl-": v, "OH-": max(oh0 - v, 0), "Na+": oh0}


# ------------------------------------------------------------------ 問106（p11 の A〜E）
Q106_ADDED = [0, 1, 2, 3, 4]      # 加えた NaOH の組数（A〜E）
Q106_START_HCL = 2


def q106_beaker(i):
    """問106：ビーカー A〜E（i＝0〜4）。塩酸 2 組に NaOH を i 組加えたもの。"""
    return mix_hcl_naoh(Q106_START_HCL, Q106_ADDED[i])


# ------------------------------------------------------------------ 電極・イオンの移動
def ion_destination(charge_sign):
    """陽イオン（＋）は陰極（−）へ、陰イオン（−）は陽極（＋）へ。"""
    return "陰極" if charge_sign > 0 else "陽極"


def migration_front(t, speed=1):
    """イオンが移動して色が広がった距離（相対値）。電圧を加えた時間 t に比例。"""
    return speed * t


# ------------------------------------------------------------------ グラフ用（塩酸 HCl h 組 に NaOH x 組）
def curve_hcl_naoh(h, x):
    """HCl h 組に NaOH を x 組まで加えたときの粒子数（実数 x でよい）。折れ点は x ＝ h（完全に中和）。"""
    h, x = F(h), F(x)
    w = min(h, x)
    return {"H+": h - w, "Cl-": h, "Na+": x, "OH-": x - w, "H2O": w}


def curve_h2so4_baoh2(a, b):
    """硫酸 a 組に Ba(OH)₂ を b 組まで加えたときの粒子数。折れ点は b ＝ a。"""
    return mix_h2so4_baoh2(F(a), F(b))
