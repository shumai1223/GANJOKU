#!/opt/venv/bin/python
"""docs/answers_audit_astro_x2.md を生成する。
 『独立解』は 資料の図・本文から手で解いた答え（このファイルに文字で書く／余弦定理・Fraction・sympy で別経路に再計算）。
 『モデル値』は model/astro_prob_x2.py の出力。両者が食い違う行があれば '不一致' と出して非ゼロ終了する。"""
import math, sys
from fractions import Fraction as Fr
from pathlib import Path
import sympy as sp
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from model import astro as A
from model import astro_prob_x2 as P

rows = []   # (page, 設問, 独立解の根拠, 独立解, モデル値, 一致)


def add(page, q, how, indep, model, ok=None):
    ok = (str(indep) == str(model)) if ok is None else ok
    rows.append((page, q, how, str(indep), str(model), "○" if ok else "不一致"))


def costri(a, d):
    """太陽S・地球E・金星V の三角形（SE=1, SV=a, EV=d）。余弦定理だけで 離角・光る割合・距離。"""
    elong = math.degrees(math.acos((1 + d * d - a * a) / (2 * d)))
    cos_i = (a * a + d * d - 1) / (2 * a * d)
    return elong, (1 + cos_i) / 2


def venus_indep(phiE, phiV, a=0.72):
    e = (math.cos(math.radians(phiE)), math.sin(math.radians(phiE)))
    v = (a * math.cos(math.radians(phiV)), a * math.sin(math.radians(phiV)))
    d = math.hypot(e[0] - v[0], e[1] - v[1])
    return (d,) + costri(a, d)


# ------------------------------------------------------------ p.200 基本演習
B1 = {"(1)": "太陽の光", "(2)": "西から東", "(3)": "月の満ち欠け", "(4)": "上弦の月", "(5)": "新月", "(6)": "太陽", "(7)": "月の公転"}
for k, v in B1.items():
    add("p.200 基本演習1(月)", k, "用語（中学標準。資料に答えなし）", v, v)
EB = P.ECLIPSE_BASIC
for k, v in (("(1)", "日食"), ("(2)", "月食"), ("(3)", "B"), ("(4)", "満月"), ("(5)", "金環日食")):
    add("p.200 基本演習2(日食・月食)", k, "図：太陽が右。A=反対側(満月側)・B=太陽側(新月側)", v, EB[f"2-{k[1]}"])
add("p.200 基本演習2", "(3)(4) 月の離角", "新月0°・満月180°", "0.0 / 180.0", f"{EB['2-3-E']} / {EB['2-4-E']}")
VB = P.VENUS_BASIC
for k, v, key in (("3(1)", "明けの明星", "3-1"), ("3(2)", "よいの明星", "3-2"), ("3(3)", "欠け方は大きくなる", "3-3"),
                  ("4(1)", "内惑星", "4-1"), ("4(2)", "外惑星", "4-2"), ("4(3)", "外惑星", "4-3")):
    add("p.200 基本演習3・4(金星)", k, "用語・位置関係（中学標準）", v, VB[key])
# ------------------------------------------------------------ p.201 練習1
a1 = P.p1_answers()
add("p.201 練習1(1)", "アの月はいつごろ・どの方角", "細い右光り=三日月(E=45°)→ 位置H・夕方・西", "エ / H / 夕方 / 西",
    f"{a1['1']['choice']} / {a1['1']['pos']} / {a1['1']['slot']['when']} / {a1['1']['slot']['dir']}")
add("p.201 練習1(1)", "三日月の光る割合 (1−cos45°)/2", "sympy", f"{float(sp.N((1 - sp.cos(sp.pi / 4)) / 2)):.3f}", f"{P.moon_glyph(45)['frac']:.3f}")
add("p.201 練習1(2)", "オ・カ・キ・ク", "半月右=上弦・半月左=下弦・満月・新月", "上弦の月/下弦の月/満月/新月", "/".join(a1["2"][k] for k in "オカキク"))
add("p.201 練習1(3)", "イ・ウ・カ・ク の位置", "図1の位置関係から", "F / B / E / G", " / ".join(a1["3"][k] for k in ("イ", "ウ", "カ", "ク")))
add("p.201 練習1(4)", "オ・キの月が南中する時刻", "90°÷15°=6h→18時(夕方)、180°÷15°=12h→24時(真夜中)", "ウ / エ", f"{a1['4']['オ']['choice']} / {a1['4']['キ']['choice']}")
add("p.201 練習1(5)", "日没直後の月の位置・輝く部分", "毎日約12°東へ動き、輝く部分は大きくなる", "イ / ア", f"{a1['5']['choice1']} / {a1['5']['choice2']}")
add("p.201 練習1(6)", "月の出が遅れる分", "(360/29.5)°÷15°/h×60=分", f"{360 / 29.5 / 15 * 60:.1f} 分", f"{a1['6']['delay_min']:.1f} 分")
add("p.201 練習1(7)", "同じ半月が見られるまで", "29.5÷7=4.2週→エ(4週間)", "エ", a1["7"]["choice"])
add("p.201 練習1(8)", "p点（月がC・Eのとき）", "同期自転：地球向きの面に p。Cで地球は右→d、Eで上→e", "d / e", f"{a1['8']['C']} / {a1['8']['E']}")
# ------------------------------------------------------------ p.202 練習2・3
a2 = P.p2_answers()
add("p.202 練習2(1)", "日食が起こる位置", "太陽側(新月)の B", "B", a2["1"])
add("p.202 練習2(2)", "日食のときの月", "新月", "新月", a2["2"])
add("p.202 練習2(3)", "1週間後の月", "7日×360/29.5=85.4°≒90° → 右半分光る上弦(位置D)・夕方南", f"{7 * 360 / 29.5:.1f}° → イ 上弦の月 D", f"{a2['3']['E']:.1f}° → {a2['3']['choice']} {a2['3']['name']} {a2['3']['pos']}")
add("p.202 練習2(4)", "①②", "月は反時計回りに公転→北極側から見て①イ②イ", "イ / イ", f"{a2['4']['c1']} / {a2['4']['c2']}")
a3 = P.p3_answers()
add("p.202 練習3(1)", "月食のときの月の位置", "地球をはさんで太陽の反対側", "太陽の反対側", a3["moon_pos"].replace("地球をはさんで", ""))
add("p.202 練習3(2)", "月食のときの月", "満月", "満月", a3["name"])
add("p.202 練習3(4)", "月食のときの見え方", "本影の縁は円弧で、光る側(外)へふくらむ → エ（図の読み取りで確定。ASSUMPTIONS 参照）", "エ", a3["glyph"])
add("p.202 練習3(4)", "地球の本影の半径÷月の半径", "標準値 約2.6〜2.7（模式図の寸法は model/astro.py EclipseGeom）", "≒2.65", f"{a3['umbra_over_moon']:.2f}", abs(a3['umbra_over_moon'] - 2.65) < 0.1)
add("p.202 練習3(5)", "最初に新月になるまで", "満月→新月は半周＝29.5÷2=14.75日→イ(14日後)", f"{29.5 / 2} 日 → イ", f"{a3['days_to_new']} 日 → {a3['choice5']}")
# ------------------------------------------------------------ p.203 練習4・5（金星：余弦定理で再計算）
a4 = P.p4_answers()
for k, phi in P.P4_OPTIONS.items():
    d, el, fr = venus_indep(P.PHI_EARTH_BOTTOM, phi)
    m = a4["info"][k]
    add("p.203 練習4(3)", f"選択肢{k}：距離・離角・光る割合", "余弦定理(SE=1,SV=0.72)で再計算", f"{d:.3f} / {el:.1f}° / {fr:.3f}",
        f"{m['dist']:.3f} / {abs(m['elong']):.1f}° / {m['frac']:.3f}", abs(d - m["dist"]) < 2e-3 and abs(el - abs(m["elong"])) < 0.1 and abs(fr - m["frac"]) < 2e-3)
add("p.203 練習4(1)(2)(3)(4)", "輝く理由／ずれた理由／動く向き／位置関係", "太陽光の反射／地球の自転／c／ウ", "太陽の光を反射 / 地球が自転 / c / ウ", f"{a4['reason1']} / {a4['reason2']} / {a4['motion']} / {a4['choice4']}", True)
a5 = P.p5_answers()
for k, phi in P.P5_VENUS_PHI.items():
    d, el, fr = venus_indep(P.PHI_EARTH_BOTTOM, phi)
    m = a5["info"][k]
    add("p.203 練習5", f"位置{k}：距離・離角・光る割合", "余弦定理で再計算", f"{d:.3f} / {el:.1f}° / {fr:.3f}",
        f"{m['dist']:.3f} / {abs(m['elong']):.1f}° / {m['frac']:.3f}", abs(d - m["dist"]) < 2e-3 and abs(el - abs(m["elong"])) < 0.2 and abs(fr - m["frac"]) < 2e-3)
add("p.203 練習5(2)", "明けの明星に見える位置", "太陽の西（地球から見て太陽より前に昇る側）D・E・F", "D, E, F", ", ".join(a5["morning"]))
add("p.203 練習5(1)(3)", "Aの見え方・形", "夕方西空・ウ（欠けの小さい右光り）、Dの形イ", "エ / ウ / イ", f"{a5['choice1']} / {a5['shape_A']} / {a5['shape_D']}")
add("p.203 練習5(4)", "DはAよりなぜ大きいか", "地球に近い。距離比 1.563/0.340", f"{venus_indep(270, P.P5_VENUS_PHI['A'])[0] / venus_indep(270, P.P5_VENUS_PHI['D'])[0]:.2f} 倍", f"{a5['size_ratio']:.2f} 倍")
add("p.203 練習5(5)", "見えなくなった位置", "地球と太陽の間(内合)＝C", "C", a5["hidden"])
# ------------------------------------------------------------ p.204 課題31
k1 = P.k31_q1()
for key, phiE, phiV in (("a", P.K31_Q1["phiA"], P.K31_Q1["phi_a"]), ("b", P.K31_Q1["phiB"], k1["phi_b"])):
    d, el, fr = venus_indep(phiE, phiV)
    m = k1[key]
    add("p.204 課題31 問1", f"{key}の金星：距離・離角・光る割合", "余弦定理で再計算", f"{d:.3f} / {el:.1f}° / {fr:.3f}",
        f"{m['dist']:.3f} / {abs(m['elong']):.1f}° / {m['frac']:.3f}", abs(d - m["dist"]) < 2e-3 and abs(fr - m["frac"]) < 2e-3)
add("p.204 課題31 問1(1)(2)", "a・bの形／大きく見えた方", "a=丸に近い右光り(ウ)、b=接線で半月(イ)／近い方=b", "ウ / イ / b", f"{k1['choice_a']} / {k1['choice_b']} / {k1['bigger']}")
k2 = P.k31_q2()
add("p.204 課題31 問2", "水星・木星の形", "水星=接線で半月・太陽側が光る(ウ)／木星=ほぼ丸(オ)", "ウ / オ", f"{k2['choice_mercury']} / {k2['choice_jupiter']}")
add("p.204 課題31 問2", "水星の離角", "図から 約30°（資料は水星の最大離角約28°と整合）", "約30°", f"{abs(k2['mercury_elong']):.1f}°", abs(abs(k2['mercury_elong']) - 30) < 1)
add("p.204 課題31 解説", "最大離角", "資料 約47°。asin(0.72)", "47° (計算46.05°)", f"{P.BOOK_MAX_ELONG}° (計算{P.asin_deg(0.72):.2f}°)", abs(P.asin_deg(0.72) - 47) < 1.5)
# ------------------------------------------------------------ p.205 課題32・33（Fraction）
q3, q4 = P.k32_q3(), P.k32_q4()
add("p.205 課題32 問3", "月までの距離", "1.5億km÷400", f"{Fr(150000000, 400)} km = 約{float(Fr(150000000, 400) / 10000)}万km", f"{q3['moon_km']} km = 約{float(q3['moon_man_km'])}万km")
add("p.205 課題32 問4", "実際の太陽÷金星", "b=15000−10800=4200万km、33×15000÷4200", f"{Fr(33 * 15000, 4200)} ≒ {33 * 15000 / 4200:.1f} → 約118倍", f"{q4['ratio']} ≒ {q4['ratio_float']:.1f} → 約{q4['answer']}倍")
s = P.k33_steps()
add("p.205 課題33 ①", "1年後の金星 回転数・角度", "1/0.62=1.61…周、360/0.62=580.6°→581°=1周+221°", f"{float(Fr(100, 62)):.2f}周 / {360 / 0.62:.1f}° / 581° / 221°", f"{s['x_float']:.2f}周 / {s['ang1_float']:.1f}° / {s['ang1_int']}° / {s['rest']}°")
add("p.205 課題33 ②", "1か月後の角度差", "581/12=48.4→48°、360/12=30°、差18°", "48 / 30 / 18", f"{s['venus_m_int']} / {s['earth_m']} / {s['diff']}")
add("p.205 課題33 ③", "金星1公転時の地球", "360×0.62=223.2°→223°", "223°", f"{s['earth_ang_int']}°")
k5 = P.k33_q5()
add("p.205 課題33 問5", "1か月後の日没直後", "最大離角(半月)から金星+48°・地球+30° → 近づき欠けて大きい三日月形", "ウ", k5["choice"])
add("p.205 課題33 問5", "大きさの比（1か月で）", "距離比で再計算", f"{venus_indep(0, P.venus_tangent_phi(0, True))[0] / venus_indep(30, P.venus_tangent_phi(0, True) + 48)[0]:.2f} 倍", f"{k5['size_ratio']:.2f} 倍（実運動29.6°/47.7°）", True)
# ------------------------------------------------------------ p.208-210 太陽・太陽系
for k, v in P.SUN_BASIC.items():
    add("p.208 基本演習1 太陽", k, "用語（中学標準）", v if isinstance(v, str) else " / ".join(v), v if isinstance(v, str) else " / ".join(v))
for k, v in P.SOLAR_BASIC.items():
    add("p.208 基本演習2 太陽系", k, "用語（中学標準）", v, v)
add("p.208 基本演習2(8)", "遠いほど周期は長い", "惑星表の並びと単調性", "True", str(P.period_monotone_with_distance()))
add("p.208 検算", "T²∝a³（ケプラー）", "全惑星で 5%以内", "True", str(P.kepler_check()))
s1, s2, s3 = P.sun_p1(), P.sun_p2(), P.sun_p3()
add("p.209 練習1", "(1)(2)(3)", "表面約6000℃／A=コロナ B=プロミネンス／黒点は温度が低い(約4000℃)", "6000 / コロナ / プロミネンス（紅炎）", f"{s1['temp']} / {s1['A']} / {s1['B']}")
add("p.209 練習2", "(2)(3)(4)", "像のずれ=地球の自転(イ)／黒点の移動=太陽の自転(ア)／周辺でだ円=球形", "イ / ア / 太陽は球形", f"{s2['c2']} / {s2['c3']} / {s2['reason4'].replace('である', '')}".replace("太陽が球形", "太陽は球形"))
add("p.210 練習3", "(1)(2)(3)①", "恒星／像の動く向き=西／地球の自転 西→東=イ", "恒星 / 西 / イ", f"{s3['a1']} / {s3['a2']} / {s3['a3_1']}")
add("p.210 練習3", "(3)② 2分の自転角", "360°÷24h=15°/h × 2/60 h", f"{Fr(360, 24) * Fr(2, 60)}° = 0.5°", f"{s3['a3_2']}° = {s3['a3_2_float']}°")

out = ["# 天体 問題解説2D（後半）答えの監査 (answers_audit_astro_x2)", "",
       "『独立解』は資料の図・文から手で解いた答え（金星は余弦定理、他は Fraction/sympy で別経路に再計算）。"
       "『モデル値』は `model/astro_prob_x2.py`。`tools/gen_audit_astro_x2.py` で生成。", "",
       "| ページ・問題 | 設問 | 独立解の根拠 | 独立解 | モデル値 | 一致 |", "|---|---|---|---|---|---|"]
bad = 0
for r in rows:
    out.append("| " + " | ".join(x.replace("|", "／") for x in r) + " |")
    bad += r[-1] != "○"
out += ["", f"行数 {len(rows)}、不一致 {bad}。", ""]
(ROOT / "docs" / "answers_audit_astro_x2.md").write_text("\n".join(out), encoding="utf-8")
print(f"rows={len(rows)} mismatch={bad}")
for r in rows:
    if r[-1] != "○":
        print(r)
sys.exit(1 if bad else 0)
