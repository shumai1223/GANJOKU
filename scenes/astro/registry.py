"""天体の章の一覧（tools/build.py が読む）。概念3Dシーン（a*.py）→ 問題解説2D（probs_x1_*, probs_x2_*）の順。
章の構成は 公転と星座 → 太陽の動きと季節 → 月 → 日食・月食 → 金星 → 太陽と太陽系。
reg_x1.CH_X1 / reg_x2.CH_X2 は資料のページ順（章ごとに並べ替えて使う）。"""
from scenes.astro.reg_x1 import CH_X1
from scenes.astro.reg_x2 import CH_X2


def _s(lst):
    return [(f, c) for f, c in lst]


def _pick(lst, names):
    d = {c: (f, c) for f, c in lst}
    return [d[n] for n in names if n in d]


A = lambda f, c: (f"scenes/astro/{f}.py", c)

X1 = {c: (f, c) for f, c in CH_X1}
X2 = {c: (f, c) for f, c in CH_X2}


def x1(*names):
    return [X1[n] for n in names]


def x2(*names):
    return [X2[n] for n in names]


CH1 = [A("a1_orbit", "A1Orbit")] + x1("ProbsX1P184A", "ProbsX1P185A", "ProbsX1P185B", "ProbsX1P185C",
                                       "ProbsX1P184B", "ProbsX1P186A", "ProbsX1P186B", "ProbsX1P187",
                                       "ProbsX1K27A", "ProbsX1K27B", "ProbsX1K28A", "ProbsX1K28B")
CH2 = [A("a2_sky", "A2Sky"), A("a2_axis", "A2Axis"), A("a3_path", "A3Path"), A("a3b_seasons", "A3bSeasons")] + x1(
    "ProbsX1S190", "ProbsX1S191", "ProbsX1P192A", "ProbsX1P192B", "ProbsX1P193B", "ProbsX1P194A",
    "ProbsX1P194B", "ProbsX1P195A", "ProbsX1P195B", "ProbsX1P193A", "ProbsX1P196A", "ProbsX1P196B",
    "ProbsX1K29", "ProbsX1K30A", "ProbsX1K30B")
CH3 = [A("a4_moon", "A4Moon")] + x2("ProbsX2MoonBasic", "ProbsX2MoonP1a", "ProbsX2MoonP1b")
CH4 = [A("a4b_solar", "A4bSolar"), A("a4b_lunar", "A4bLunar")] + x2(
    "ProbsX2EclipseBasic", "ProbsX2EclipseP2a", "ProbsX2EclipseP2b", "ProbsX2EclipseP3a", "ProbsX2EclipseP3b")
CH5 = [A("a5_venus", "A5Venus")] + x2(
    "ProbsX2VenusBasic", "ProbsX2VenusBasic2", "ProbsX2VenusP4a", "ProbsX2VenusP4b", "ProbsX2VenusP5a", "ProbsX2VenusP5b",
    "ProbsX2K31Method", "ProbsX2K31Q1", "ProbsX2K31Q2", "ProbsX2K32Method", "ProbsX2K32Q3", "ProbsX2K32Q4",
    "ProbsX2K33Method", "ProbsX2K33Q5")
CH6 = [A("a6_sun", "A6Sun")] + x2(
    "ProbsX2SunBasic", "ProbsX2SolarBasic1", "ProbsX2SolarBasic2", "ProbsX2SunP1", "ProbsX2SunP2a", "ProbsX2SunP2b",
    "ProbsX2SunP3", "ProbsX2Final")

CHAPTERS = [
    {"title": "1 公転と星座", "scenes": CH1},
    {"title": "2 太陽の動きと季節", "scenes": CH2},
    {"title": "3 月の満ち欠け", "scenes": CH3},
    {"title": "4 日食と月食", "scenes": CH4},
    {"title": "5 金星と惑星の見え方", "scenes": CH5},
    {"title": "6 太陽と太陽系", "scenes": CH6},
]
