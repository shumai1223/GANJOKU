"""物理（理科1）の数値・答え・図の座標を計算する唯一の場所。シーンには数値を手打ちしない。

規約（docs/CONVENTIONS.md 5章）
  * 質量 m[kg] の重力 = 10 m [N]（資料「100 g の物体にはたらく重力は 1 N」＝ g = 10 N/kg）。
  * 斜面は三角比を使わず、30°・45°・60° の三角定規の辺の比だけで解く。
      30°: 斜辺 : 高さ : 底辺 = 2 : 1 : √3
      45°: 斜辺 : 高さ : 底辺 = √2 : 1 : 1
      60°: 斜辺 : 高さ : 底辺 = 2 : √3 : 1
  * 有理数は fractions.Fraction、無理数（√2, √3）は sympy で厳密に持つ。

導出式の要点（各関数の docstring にも書く）
  仕事 W[J] = 力 F[N] × 力の向きに動いた距離 s[m]
  仕事の原理: 道具を使っても仕事は変わらない  F_道具 × s_道具 = F_直接 × s_直接
  仕事率 P[W] = W[J] / t[s] = F[N] × v[m/s]
  位置エネルギー U = m g h = 10 m h [J]、運動エネルギー K = (1/2) m v²、力学的エネルギー E = U + K（保存）
"""
from fractions import Fraction as Fr
import sympy as sp

G = Fr(10)           # 1 kg の物体にはたらく重力 [N]
SQ2, SQ3 = sp.sqrt(2), sp.sqrt(3)


def fr(x):
    return x if isinstance(x, Fr) else Fr(str(x))


def weight(m_kg):
    """質量 m[kg] の重力[N] = 10 m"""
    return fr(m_kg) * G


def work(F, s):
    """仕事 W = F × s [J]"""
    return fr(F) * fr(s)


def power(W, t):
    """仕事率 P = W / t [W]"""
    return fr(W) / fr(t)


def power_fv(F, v):
    """仕事率 P = F × v [W]（W/t = F s / t = F v）"""
    return fr(F) * fr(v)


# ====================== 1. 仕事（p142 基本演習①、p143 練習1） ======================
def b142_work3():
    """基本演習①(3)  2 N で 3 m → W = 2×3 = 6 J"""
    F, s = Fr(2), Fr(3)
    return dict(F=F, s=s, W=work(F, s))


def b142_work5a():
    """基本演習①(5)①  重さ10 N を 2 m 持ち上げる。力＝重さ 10 N（持ち上げる力は重力とつり合う）、W = 10×2 = 20 J"""
    F, s = Fr(10), Fr(2)
    return dict(F=F, s=s, W=work(F, s))


def b142_work5b():
    """基本演習①(5)②  摩擦のある床で 50 N、4 m → W = 50×4 = 200 J"""
    F, s = Fr(50), Fr(4)
    return dict(F=F, s=s, W=work(F, s))


def r143_1():
    """練習1  木片500 g（重さ 5 N）を水平な床でばねばかりで引く。
    (1) 動かない → 動いた距離 0 → W = 1×0 = 0 J
    (2)① 一定の速さ → 引く力と摩擦力がつり合う → 摩擦力 = 3 N   ② 80 cm = 0.8 m → W = 3×0.8 = 2.4 J
    (3) 車輪をつけると摩擦力が小さくなる → 引く力が小さい → 同じ距離なら仕事は小さくなる"""
    return dict(m=Fr(500, 1000), weight=weight(Fr(500, 1000)), F1=Fr(1), s1=Fr(0), W1=work(1, 0),
                F2=Fr(3), friction=Fr(3), s2_cm=Fr(80), s2=Fr(80, 100), W2=work(3, Fr(80, 100)))


# ====================== 2. 仕事の原理（p142②、p143 練習2） ======================
def pulley_fixed(W, h):
    """定滑車: F = W、ひもを引く距離 = h（力の向きを変えるだけ）"""
    return dict(F=fr(W), dist=fr(h), n=1)


def pulley_movable(W, h):
    """動滑車1個: 物体を支えるひもは2本 → F = W/2、引く距離 = 2h"""
    return dict(F=fr(W) / 2, dist=fr(h) * 2, n=2)


def r143_2():
    """練習2  3 kg（重さ 30 N）を 2 m の高さへ。A: 手で直接  B: 定滑車  C: 動滑車（＋定滑車）
    (1) A: W = 30×2 = 60 J   (3) B 30 N, C 15 N   (4) B 2 m, C 4 m   (5) B 60 J, C 15×4 = 60 J
    (7) 動滑車の質量が無視できないと、動滑車ごと持ち上げるので人の仕事は 60 J より大きい"""
    Wt, h = weight(3), Fr(2)
    B, C = pulley_fixed(Wt, h), pulley_movable(Wt, h)
    return dict(m=Fr(3), Wt=Wt, h=h, A_work=work(Wt, h), B=B, C=C,
                B_work=work(B["F"], B["dist"]), C_work=work(C["F"], C["dist"]))


def b142_tools():
    """基本演習②(1)  ①動滑車: 力 1/2 倍・距離 2 倍  ②てこ（作用点20 cm, 力点80 cm）: 力 1/4 倍・距離 4 倍
    ③斜面で力 1/3 → 距離は高さの 3 倍"""
    return dict(movable=(Fr(1, 2), Fr(2)), lever=lever_ratio(20, 80), slope_force=Fr(1, 3), slope_dist=3)


def lever_ratio(act_cm, force_cm):
    """てこ: 作用点〜支点 a、支点〜力点 b とすると 力 = 重さ × a/b、力点を動かす距離 = 作用点の移動 × b/a"""
    a, b = fr(act_cm), fr(force_cm)
    return (a / b, b / a)


def r144_3():
    """練習3  OA=2 m, OB=0.5 m, 12 kg(=120 N) を 0.2 m 持ち上げる。A: 力点  O: 支点  B: 作用点
    (2) F×2 = 120×0.5 → 30 N   (3) 0.2×(2/0.5) = 0.8 m   (4) 30×0.8 = 24 J   (5) 120×0.2 = 24 J
    (6) 支点を B 側へずらす（OB が短く OA が長いほど力は小さい）  (7) 力点を押し下げる距離が大きくなる
    (8) 24 N のとき 24 J = 24×d → d = 1 m"""
    OA, OB, m, up = Fr(2), Fr(1, 2), Fr(12), Fr(1, 5)
    Wt = weight(m)
    F = Wt * OB / OA
    d = up * OA / OB
    return dict(OA=OA, OB=OB, m=m, Wt=Wt, up=up, F=F, d=d, W_A=work(F, d), W_B=work(Wt, up),
                F8=Fr(24), d8=work(Wt, up) / Fr(24))


def incline_force_dist(Wt, length, height):
    """斜面: F×(斜面に沿って引く距離) = 重さ×(持ち上げる高さ) → F = 重さ×高さ/長さ"""
    Wt, L, H = fr(Wt), fr(length), fr(height)
    return dict(F=Wt * H / L, dist=L, work=Wt * H)


def r144_4():
    """練習4  1.6 kg(=16 N) を斜面に沿って 60 cm 引き上げ、高さ 30 cm。
    (1) 16×0.3 = 4.8 J  (3) 4.8÷0.6 = 8 N  (4)① 12×0.5 = 6 J  ② 6 = 重さ×0.25 → 24 N = 2.4 kg"""
    Wt = weight(Fr(16, 10))
    s, h = Fr(60, 100), Fr(30, 100)
    F = Wt * h / s
    X_W = work(12, Fr(50, 100))
    X_wt = X_W / Fr(25, 100)
    return dict(m=Fr(16, 10), Wt=Wt, s=s, h=h, W=work(Wt, h), F=F, X_W=X_W, X_wt=X_wt, X_m=X_wt / G)


# 斜面（三角定規の辺の比）: 角度 → (斜辺, 高さ, 底辺)
INCLINE_SIDES = {30: (sp.Integer(2), sp.Integer(1), SQ3), 45: (SQ2, sp.Integer(1), sp.Integer(1)), 60: (sp.Integer(2), SQ3, sp.Integer(1))}


def incline_ratios(angle):
    """重さ1 のとき引く力 = 高さ/斜辺、高さ1 のとき引く距離 = 斜辺/高さ。
    30°: 1/2, 2   45°: √2/2, √2   60°: √3/2, 2√3/3"""
    L, H, B = INCLINE_SIDES[angle]
    return dict(force=sp.simplify(H / L), dist=sp.simplify(L / H), L=L, H=H, B=B)


def k17_1():
    """課題17 問1(1) 重さ10 N の台車、斜面の長さ 2.0 m、高さ 1.2 m → F = 10×1.2/2.0 = 6 N
    (2) 30°の斜面、20 cm 持ち上げ → 力 = 10×(1/2) = 5 N、距離 = 20×2 = 40 cm"""
    a = incline_force_dist(10, Fr(20, 10), Fr(12, 10))
    r = incline_ratios(30)
    return dict(a=a, F2=10 * r["force"], dist2_cm=20 * r["dist"], ratio30=r)


def k18_2():
    """課題18 問2 輪軸 小さい円盤(半径 a=20 cm)に 30 N、2 m 持ち上げる。大きい円盤(b=40 cm)のひもを引く。
    (1) F = 30×a/b = 15 N  (2) 距離 = 2×b/a = 4 m   （仕事 30×2 = 15×4 = 60 J）"""
    a, b, W, h = Fr(20), Fr(40), Fr(30), Fr(2)
    F, d = W * a / b, h * b / a
    return dict(a=a, b=b, W=W, h=h, F=F, d=d, work_load=work(W, h), work_pull=work(F, d))


def combo_same_rope(W, h, n):
    """課題19① 動滑車 n 個に1本のひも通す: 支えるひも 2n 本 → F = W/(2n)、引く距離 = 2n h"""
    return dict(F=fr(W) / (2 * n), dist=fr(h) * 2 * n, strands=2 * n)


def combo_separate(W, h, n):
    """課題19② 動滑車 n 個にそれぞれ別のひも: F = W/2^n、引く距離 = 2^n h"""
    return dict(F=fr(W) / 2 ** n, dist=fr(h) * 2 ** n)


def k19_3():
    """課題19 問3 図1(ひも1本・動滑車3個): F = W の 1/6、0.5 m 持ち上げ → 3 m。
    図2(ひもA〜C 3本): F = W の 1/8、0.5 m → 4 m"""
    h = Fr(1, 2)
    return dict(h=h, fig1=combo_same_rope(1, h, 3), fig2=combo_separate(1, h, 3))


# ====================== 3. 仕事率（p142③、p145、p147） ======================
def b142_power():
    """基本演習③(2) 100 J を 5 s → 20 W
    (3) 100 N を 2 m: 仕事 200 J。定滑車 50 s → 200/50 = 4 W、動滑車 20 s → 200/20 = 10 W"""
    Wk = work(100, 2)
    return dict(P2=power(100, 5), Wk=Wk, P_fixed=power(Wk, 50), P_movable=power(Wk, 20))


def r145_5():
    """練習5 20 kg(=200 N) を 3 m。実験1: 垂直に 20 s。実験2: 斜面 6 m を引く。
    (1) A: 200×3 = 600 J、B: 100×6 = 600 J（仕事の原理）  (2) 600/20 = 30 W
    (3) 600/40 = 15 s  (4) 600 = F×6 → 100 N  (5)① 6/0.5 = 12 s ② 600/12 = 50 W
    (6) 能率がよい＝仕事率が大きい → B(50 W > 30 W)"""
    Wt = weight(20)
    W1 = work(Wt, 3)
    t1 = Fr(20)
    F_B = W1 / 6
    t_B = Fr(6) / Fr(1, 2)
    return dict(Wt=Wt, h=Fr(3), W_A=W1, P_A=power(W1, t1), t_C=W1 / 40, F_B=F_B, W_B=work(F_B, 6),
                t_B=t_B, P_B=power(W1, t_B), better="B")


def r145_6():
    """練習6 高さ 9 m の階段。体重(kg) A40 B60 C54、時間 15/18/18 s。体重 kg → 重力 10 倍 [N]。
    仕事 = 体重(N)×9: A 3600, B 5400, C 4860 J。仕事率: A 240, B 300, C 270 W
    (1) B・5400 J  (2) B・300 W  (3) A が B と同じ仕事率(300 W) → 3600/300 = 12 s"""
    H = Fr(9)
    rows = {}
    for k, m, t in (("A", 40, 15), ("B", 60, 18), ("C", 54, 18)):
        Wk = work(weight(m), H)
        rows[k] = dict(m=Fr(m), t=Fr(t), Wt=weight(m), W=Wk, P=power(Wk, t))
    best_W = max(rows, key=lambda k: rows[k]["W"])
    best_P = max(rows, key=lambda k: rows[k]["P"])
    return dict(H=H, rows=rows, best_W=best_W, best_P=best_P, t_A=rows["A"]["W"] / rows[best_P]["P"])


def k20_4():
    """課題20 問4 20 N、速さ 0.3 m/s → P = F×v = 20×0.3 = 6 W。距離(30 cm でも 1.5 m でも)に関係なく 6 W"""
    F, v = Fr(20), Fr(3, 10)
    P = power_fv(F, v)
    out = {}
    for s in (Fr(3, 10), Fr(15, 10)):
        t = s / v
        out[s] = dict(s=s, t=t, W=work(F, s), P=power(work(F, s), t))
    return dict(F=F, v=v, P=P, cases=out)


# ====================== 4. 力学的エネルギー ======================
def pe(m, h):
    """位置エネルギー U = m g h = 10 m h [J]"""
    return weight(m) * fr(h)


def ke(m, v):
    """運動エネルギー K = (1/2) m v² [J]"""
    return fr(m) * fr(v) ** 2 / 2


def speed_after_drop(h):
    """なめらかな面で高さ h[m] 降りた速さ v: (1/2) v² = g h → v = √(2 g h)  [sympy]"""
    return sp.sqrt(2 * 10 * sp.nsimplify(h))


def slide_bars(total, x):
    """台車が斜面を距離割合 x(0〜1) だけ下ったとき（▼3）: 位置 = total×(1−x)、運動 = total×x。和は一定"""
    x = fr(x)
    return dict(pe=fr(total) * (1 - x), ke=fr(total) * x)


def bars_from_height(total, h, h_top):
    """高さ h の点: 位置エネルギー ∝ h、運動エネルギー = 全体 − 位置（保存）"""
    p = fr(total) * fr(h) / fr(h_top)
    return dict(pe=p, ke=fr(total) - p)


# 基本演習(5)の4つのグラフ（横 0〜5 の升目、縦 0〜4 の升目）。x→(位置E, 運動E, 力学E)
def graph_b150(kind, x):
    """p150 基本演習②(5)。x は 0〜5。力学的エネルギーは保存されるので 位置+運動 = 一定
    ① 台車: 位置 3−x (x≤3)、0。全体3         ② 球: 位置 0 (x≤3)、x−3。全体2
    ③ レール A→B: 位置 4((x−2.5)/2.5)²、全体4  ④ ふりこ A→B→C: 位置 2((x−2.5)/2.5)²、全体2"""
    x = float(x)
    if kind == 1:
        U, E = max(3 - x, 0.0), 3.0
    elif kind == 2:
        U, E = max(x - 3, 0.0), 2.0
    elif kind == 3:
        U, E = 4 * ((x - 2.5) / 2.5) ** 2, 4.0
    elif kind == 4:
        U, E = 2 * ((x - 2.5) / 2.5) ** 2, 2.0
    else:
        raise ValueError(kind)
    return U, E - U, E


def b150_answers():
    """基本演習p150 の語句。(1)エネルギー (2)①位置エネルギー・高い・質量 ②運動エネルギー・速さ・質量
    (2)(1)① 減少 ② 増加 ③ 変わらない（一定） (2) 力学的エネルギー (3) 力学的エネルギー保存の法則 (4) 熱"""
    return dict(a1="エネルギー", a2_1=("位置エネルギー", "高い", "質量"), a2_2=("運動エネルギー", "速さ", "質量"),
                s1=("減少する", "増加する", "変わらない（一定）"), name="力学的エネルギー",
                law="力学的エネルギー保存の法則", heat="熱")


def r151_1():
    """練習1  表1: 質量 1.0 kg、高さ 3,6,9,12 cm → 距離 1,2,3,4 cm（d = h/3）。表2: 質量 1.0,1.5,2.0,2.5 kg → 2,3,4,5 cm（d = 2m、高さは同じ）
    (1) 表1で m=1.0 kg, d=2.0 cm → h = 6.0 cm
    (2) d ∝ m×h。m=1.0,h=6.0 で 2.0 cm → 2.0 kg, 15.0 cm は 2.0×(2.0/1.0)×(15/6) = 10 cm"""
    t1 = [(h, Fr(h) / 3) for h in (3, 6, 9, 12)]
    t2 = [(m, 2 * fr(m)) for m in ("1.0", "1.5", "2.0", "2.5")]
    h_exp2 = Fr(6)
    d2 = Fr(2) * (fr("2.0") / 1) * (fr("15.0") / h_exp2)
    return dict(table1=t1, table2=t2, h_exp2=h_exp2, d=d2)


def r151_2():
    """練習2  図2: 質量 20,30,60 g の直線。60 g: 高さ14 cm で 14 cm、30 g: 7 cm、20 g: 14/3 cm  → d = m h/60
    (1) 30 g, 8 cm → 30×8/60 = 4 cm  (2) h=12 cm → d = m×12/60 = m/5（原点を通る直線、70 g で 14 cm）
    (3) 位置エネルギー ∝ m×h：30×12 = 360 = 60×h → h = 6 cm   (4) 48 g, 10 cm → 48×10/60 = 8 cm"""
    k = Fr(1, 60)
    return dict(k=k, A1=fr(30) * 8 * k, line12=lambda m: fr(m) * 12 * k, A3=fr(30) * 12 / 60, A4=fr(48) * 10 * k)


def r152_3():
    """練習3  表1(質量1.0 kg): 速さ 30,60,90 cm/s → 5,20,45 cm（d ∝ v²: 5×(v/30)²）。表2(30 cm/s): 質量 1,2,3 kg → 5,10,15（d ∝ m）
    (1) 運動エネルギー ∝ 質量 × 速さの2乗（速さと質量）  (2) 2.5 kg → 5×2.5 = 12.5 cm"""
    t1 = [(v, Fr(5) * Fr(v, 30) ** 2) for v in (30, 60, 90)]
    t2 = [(m, Fr(5) * m) for m in (1, 2, 3)]
    return dict(table1=t1, table2=t2, A2=Fr(5) * Fr(5, 2))


def r152_4():
    """練習4  1秒に60打点 → 6打点 = 0.1 s。(1) d区間 8.9 cm → 8.9/0.1 = 89 cm/s
    (2) 運動E = 全体 − 位置E（位置E 2→0 のとき 0→2）
    (3)① 斜面の傾きが大きい → 速さのふえ方は大きくなる  ② 同じ高さ(P と Q) → R での速さは同じ"""
    dt = Fr(6, 60)
    return dict(dt=dt, v=fr("8.9") / dt)


def r153_5():
    """練習5 (1) x = y（同じ）  (2) なめらか → 力学的エネルギー保存。同じ高さ h・同じ質量 → 基準面での運動E は同じ(= mgh)"""
    return dict(answer="x = y")


def r153_6():
    """練習6 (1) D から真上へ飛び出した直後、はたらく力は重力だけ（下向き）→ エ
    (2) 真上へ → 最高点で運動E=0 → A と同じ高さ → イ
    (3) U_A = 4 U_D（U_D = 1 とする）全体 4。C: 運動E = 4 − 0 = 4、D: 運動E = 4 − 1 = 3 → C : D = 4 : 3"""
    UA, UD = Fr(4), Fr(1)
    return dict(UA=UA, UD=UD, K_C=UA - 0, K_D=UA - UD, ratio=(UA - 0, UA - UD), a1="エ", a2="イ")


def r154_7():
    """練習7 図1: A の高さを 2 とすると D=1, E=2（A と同じ）, F=3, G=1。
    (1) E 点（イ）: 力学的エネルギー保存 → A と同じ高さまで上がる（F は A より高い）
    (2) 運動E = 全体(=Aの位置E) − 位置E: A 0 → B 全体 → C まで全体 → D は全体−D の位置E
    (3) 斜面CG: G は A より低い。G から斜めにとび出す → 最高点でも横向きの速さが残る → A と同じ高さまでは上がらない → イ"""
    hA, hD, hE, hF, hG = Fr(2), Fr(1), Fr(2), Fr(3), Fr(1)
    return dict(hA=hA, hD=hD, hE=hE, hF=hF, hG=hG, K_D=hA - hD, total=hA)


# ふりこ（練習8）: 糸の長さ L=10 升、C が最下点。A,E の高さ 5、B 2.5、D 1.5（升）。m g = 1/升 とする
PEND8 = dict(L=10.0, hA=5.0, hE=5.0, hB=2.5, hD=1.5, hC=0.0)


def pend8_points():
    """ふりこの支点を原点、鉛直下向きを −y とした各点の座標[升]。A,B は左、D,E は右。x=±√(L²−(L−h)²)"""
    L = PEND8["L"]
    pts = {}
    for k, side in (("A", -1), ("B", -1), ("C", 0), ("D", 1), ("E", 1)):
        h = PEND8["h" + k]
        pts[k] = (side * (L ** 2 - (L - h) ** 2) ** 0.5, -(L - h))
    return pts


def r154_8():
    """練習8 (1) 速さ: 最下点Cが最大、その次に低いD、B、最後に E(=0): C → D → B → E
    (2) B: 位置p・運動q、D: 位置r・運動s。保存より p+q = r+s（= A の位置E）
    (3) 初めの高さをAより高くする（または Aで下向きに初速を与える）  (4) E は速さ0 → 重力だけ → 真下（え）
    (5) くぎにかかっても力学的エネルギー保存 → A と同じ高さ（イ）"""
    total = Fr(str(PEND8["hA"]))
    pe_ = {k: Fr(str(PEND8["h" + k])) for k in "ABCDE"}
    ke_ = {k: total - pe_[k] for k in "ABCDE"}
    order = sorted("BCDE", key=lambda k: -ke_[k])
    return dict(total=total, pe=pe_, ke=ke_, order=order)


def k21_1():
    """課題21 問1 図2: P の位置エネルギーを 1 とする。P=1, R=1/2, Q=0, S=3（S で一瞬静止）。全体 = 3
    (1) 離した位置は S と同じ高さ → 3 倍  (2) K_R/K_P = (3−1/2)/(3−1) = 5/4 倍  (3) K_Q/U_R = 3/(1/2) = 6 倍"""
    U = dict(P=Fr(1), Q=Fr(0), R=Fr(1, 2), S=Fr(3))
    E = U["S"]
    K = {k: E - U[k] for k in U}
    return dict(U=U, K=K, E=E, A1=E / U["P"], A2=K["R"] / K["P"], A3=K["Q"] / U["R"])


def k21_graph(x):
    """課題21 解説グラフ: 位置E 3 → 0（A→C、C は x=3）、運動E = 3 − 位置E（B: x=2 で 位置1・運動2）。D は x=5"""
    U = max(3 - x, 0.0)
    return U, 3 - U


def k22_2():
    """課題22 問2 グラフ: 40 g→(30 cm, 30 cm)、20 g→(40, 20)、10 g→(40, 10)  d = m h/40
    (1) 50 g, 8 cm → 50×8/40 = 10 cm  (2) 25 g で d = 10 cm → h = 10×40/25 = 16 cm、15 cm → 24 cm"""
    k = Fr(1, 40)
    return dict(k=k, A1=fr(50) * 8 * k, h10=Fr(10) / (fr(25) * k), h15=Fr(15) / (fr(25) * k))


# ====================== 5. 写真2問 ======================
def photo1_symbolic():
    """写真1（南山大）傾き60°、AB 間 d[m]、F[N] は斜面に沿って上向き。
    (1) W_F = F d  (2) 高さの増加 = d×(√3/2)（60°: 斜辺2 : 高さ√3）→ W_重力 = −m g (√3/2) d  (3) 垂直抗力は移動方向と垂直 → 0
    （小問(4)は出題されない）"""
    m, g, d, F = sp.symbols("m g d F", positive=True)
    return dict(W_F=F * d, W_g=-m * g * SQ3 / 2 * d, W_N=0)


def photo1_numeric(m=2, g=10, d=2, F=25):
    """数値版: m=2 kg, g=10 m/s², d=2 m, F=25 N。 W_F = 25×2 = 50 J、高さ = 2×√3/2 = √3 m、W_重力 = −2×10×√3 = −20√3 ≈ −34.6 J、W_垂直 = 0"""
    d, F, m, g = sp.Integer(d), sp.Integer(F), sp.Integer(m), sp.Integer(g)
    rise = d * SQ3 / 2
    return dict(m=m, g=g, d=d, F=F, rise=rise, W_F=F * d, W_g=-m * g * rise, W_N=sp.Integer(0),
                W_g_num=float(-m * g * rise))


def photo2_symbolic():
    """写真2  A 高さ h で静止、B は h/2、C は水平面（高さ0）、粗い面を l だけ進み D で静止。動摩擦係数 μ。
    (1) U_A = m g h  (2) 保存: m g h = m g (h/2) + (1/2) m v_B² → v_B = √(g h)
    (3) m g h = (1/2) m v_C² → v_C = √(2 g h)  (4) 摩擦力 μ m g（面が粗い水平面では垂直抗力 = m g）。
        (1/2) m v_C² = μ m g l → l = h/μ"""
    m, g, h, mu = sp.symbols("m g h mu", positive=True)
    vB = sp.sqrt(g * h)
    vC = sp.sqrt(2 * g * h)
    l = sp.solve(sp.Eq(m * g * h, mu * m * g * sp.Symbol("l")), sp.Symbol("l"))[0]
    return dict(U_A=m * g * h, vB=vB, vC=vC, l=l)


def photo2_numeric(m=2, g=10, h=Fr(18, 10), mu=Fr(1, 2)):
    """数値版 m=2 kg, g=10 m/s², h=1.8 m, μ=0.5。
    (1) U_A = 2×10×1.8 = 36 J  (2) v_B = √(g h) = √18 = 3√2 ≈ 4.2 m/s  (3) v_C = √(2×10×1.8) = √36 = 6 m/s
    (4) 摩擦力 = 0.5×2×10 = 10 N、36 J = 10 N × l → l = 3.6 m (= h/μ)"""
    m, g, h, mu = fr(m), fr(g), fr(h), fr(mu)
    U_A = m * g * h
    vB = sp.sqrt(sp.Rational(g * h))
    vC = sp.sqrt(sp.Rational(2 * g * h))
    fric = mu * m * g
    return dict(m=m, g=g, h=h, mu=mu, U_A=U_A, U_B=U_A / 2, K_B=U_A / 2, vB=sp.simplify(vB), vC=sp.simplify(vC),
                friction=fric, l=U_A / fric, h_half=h / 2)


# ====================== 6. 図の座標（縮尺つきの力の矢印など） ======================
def arrow_len(value_N, units_per_N):
    """力の矢印の長さ [Manim 単位] = 値[N] × 縮尺[単位/N]（長さは値に比例）"""
    return float(value_N) * units_per_N


def r143_1_wheel_example():
    """練習1(3) の説明用の例（資料の数値ではない）: 車輪をつけて摩擦力が 3 N → 1 N になったとする。
    80 cm 引く仕事 = 1×0.8 = 0.8 J（車輪なしの 2.4 J より小さい）"""
    base = r143_1()
    F = Fr(1)
    return dict(F=F, W=work(F, base["s2"]), W_before=base["W2"])


def lift_with_carry(Wt=10, h=2, carry=5):
    """よくある間違い: 10 N の物体を 2 m 持ち上げて水平に 5 m 運んだ。重力に逆らって力の向き（上）に動いた距離は 2 m だけ
    → 仕事（持ち上げ）= 10×2 = 20 J。水平 5 m の移動は、力（上向き）の向きと垂直なので仕事 0"""
    return dict(F=Fr(Wt), h=Fr(h), carry=Fr(carry), W=work(Wt, h), wrong=work(Wt, carry + h))


def r143_2_heavy_pulley(pulley_N=6):
    """練習2(7) の説明用の例（資料の数値ではない）: 動滑車の重さが 6 N だとすると、動滑車ごと持ち上げるので
    手の力 = (30+6)/2 = 18 N、ひもを引く距離 4 m、仕事 = 18×4 = 72 J > 60 J"""
    d = r143_2()
    F = (d["Wt"] + fr(pulley_N)) / 2
    return dict(pulley=fr(pulley_N), F=F, dist=d["C"]["dist"], W=work(F, d["C"]["dist"]), W0=d["C_work"])
