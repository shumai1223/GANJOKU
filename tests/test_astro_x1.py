"""天体・問題解説（前半 p.184〜197）の答えの検査。model/astro_prob_x1.py の値を、独立の式で再計算して assert する。"""
import math
from fractions import Fraction as Fr
import pytest
from model import astro as A
from model import astro_prob_x1 as P

EPS = 23.4


# ---- 独立の公式（モデルを使わず手で書く）
def culm(lat, dec):
    return 90.0 - lat + dec


def daylen(lat, dec):
    x = -math.tan(math.radians(lat)) * math.tan(math.radians(dec))
    return 24.0 * math.acos(max(-1.0, min(1.0, x))) / math.pi


# ---------------------------------------------------------------- 公転・星座（p184〜189）
def test_ring_rule_and_orientation():
    r = P.ring("おひつじ座", 0.0)
    names = P.ZODIAC
    assert [r[n] for n in names] == [30.0 * i for i in range(12)]           # 黄道順に反時計回り30°
    assert P.sun_dir(0) == 180 and P.south_dir(0, 24) == 0 and P.south_dir(0, 18) == 270
    assert P.east_dir(0) == 90 and P.west_dir(0) == 270
    # 地球が1か月で30°公転 → 太陽の見える星座は1つ先へ
    a = P.ring("おひつじ座", 90.0)
    assert P.months_between(a, "さそり座", "かに座") == 8                      # 240°÷30°


def test_p184():
    a = P.p184_1()
    assert a["2"][0] == 360 and a["2"][2] == 30 and abs(a["2"][1] - 360 / 365) < 1e-12
    assert a["3"] == ("公転", "東", "西") and a["4"] == "年周運動" and a["5"] == (30, 1)
    b = P.p184_1_6()
    assert b["A_is"] == "1か月後" and b["month"] == {"A": 5, "X": 4, "B": 7, "C": 1}
    c = P.p184_2()
    assert c["1"] == "西から東" and c["2"] == "黄道" and c["3"] == "黄道12星座" and c["4"] == "公転"
    assert c["5"] == {"A": "みずがめ座", "D": "さそり座"}
    assert P.MIDNIGHT_SEASON == {"オリオン座": "冬", "ペガスス座": "秋", "しし座": "春", "さそり座": "夏"}


def test_p185():
    q = P.p185_1()
    assert q["d1"] == 30.0 and q["d2"] == 0.0 and q["1_1"].startswith("ウ") and q["1_2"].startswith("イ")
    q = P.p185_2()
    assert q["1"] == 22 - 30 / 15                                            # 1か月後 +30° ＝ 2時間早く
    assert q["2_1"] == "e" and q["2_2"] == "b"
    assert q["a1"] == -90 + 30 * (-1) + 15 * (20 - 22)                      # 1か月前・2時間前
    assert q["a2"] == -90 + 60                                               # 2か月後 ＝ +60°
    q = P.p185_3()
    assert q["1"] == {"東": "ふたご座", "南": "うお座", "西": "いて座"}
    assert q["2"] == {"夕方": "ふたご座", "明け方": "いて座"}


def test_p186_p187():
    assert P.p186_4()["t"] == 20.0
    q = P.p186_5()
    assert (q["1_1"], q["1_2"], q["1_3"]) == ("しし座", "さそり座", "みずがめ座")
    assert q["2"] == "A" and q["3"] == "A" and q["4"] == "さそり座" and q["5"] == "西"
    assert P.p186_5_6() == (6 - 2 * 3) % 24 == 0                             # 3か月で6時間早く
    q = P.p187_6()
    assert q["3"] == "うお座" and q["4"] == "てんびん座" and q["5"] == 8 and q["6"] == "ふたご座"
    assert q["2_2"] == "イ"


def test_k27_k28():
    assert P.k27_1() == {"1": 4.0, "2": 18.0}
    assert P.k27_1()["1"] == 2 * 30 / 15 and P.k27_1()["2"] == 20 - 30 / 15
    q = P.k27_2()
    assert q["1"] == 21 - 45 / 15 and q["2"] == "C"
    q = P.k27_3()
    assert q["1"] == "B" and q["2_1"] == 4.0 and q["2_2"] == 3.0
    t = P.k28_midnight_table()
    assert t == {26: "ふたご座", 24: "おうし座", 22: "おひつじ座", 18: "みずがめ座"}      # 吹き出しと一致
    q = P.k28_4()
    assert q == {"1": "てんびん座", "2": "さそり座", "3": "おうし座", "4": "みずがめ座"}
    q = P.k28_5()
    assert q == {"1": "かに座", "2": "おひつじ座"}


# ---------------------------------------------------------------- 季節・南中高度（p190〜197）
def test_culmination_independent():
    for lat in (0, 26, 35, 36, 38.3, 40, 60):
        for dec in (-EPS, 0.0, EPS):
            assert A.culmination_altitude(lat, dec) == pytest.approx(culm(lat, dec), abs=0.05)


def test_p192():
    q = P.p192_1()
    assert q["alts"]["A"] == pytest.approx(30.6, abs=0.05) and q["alts"]["B"] == pytest.approx(54.0, abs=0.05) and q["alts"]["C"] == pytest.approx(77.4, abs=0.05)
    assert q["season"] == {"A": "冬至", "B": "春分・秋分", "C": "夏至"}
    assert q["daylen"]["春分・秋分"] == pytest.approx(12.0) and q["daylen"]["夏至"] == pytest.approx(daylen(36, EPS), abs=0.02)
    assert P.EARTH_192 == {"春分": "B", "夏至": "A", "秋分": "D", "冬至": "C"}


def test_p193():
    q = P.p193_1()
    assert q["season"] == "春分" and q["noon1"] == pytest.approx(54.0)
    assert q["dec2"] == pytest.approx(math.degrees(math.asin(math.sin(math.radians(EPS)) * math.sin(math.radians(30)))), abs=0.02)
    assert q["noon2"] == pytest.approx(54.0 + q["dec2"], abs=1e-6) and q["noon2"] > q["noon1"]
    assert q["most_north_after_months"] == 3
    q = P.p193_2()
    assert q["2"] == "C" and q["3"] == "r" and q["4"] == "q" and q["only"] == ["q"]
    assert P.EARTH_193_2 == {"夏至": "A", "秋分": "B", "冬至": "C", "春分": "D"}


def test_p194():
    q = P.p194_3()
    assert q["1"] == "春分" and q["2"] == "D" and q["3"] == "g" and q["4"] == ("南", "遅く")
    assert q["sunset"]["az"] > 270 and q["sunset"]["d_az"] > 0              # 北寄りに沈み、北へ動く
    # 日の入り方位の独立式: cos(az) = sinδ/cosφ → 夏至36°
    az = 360 - math.degrees(math.acos(math.sin(math.radians(EPS)) / math.cos(math.radians(36))))
    assert q["sunset"]["az"] == pytest.approx(az, abs=0.05)
    r = P.p194_4()
    assert r["f"] == EPS and r["e"] == EPS and r["d"] == 36.0
    assert r["c"] == pytest.approx(36 + EPS) and r["a"] == pytest.approx(r["c"]) and r["b"] == pytest.approx(90 - 59.4)
    assert r["(2)"] == ("b", "d") and r["(3)"] == ("ア", "カ") and r["(4)"] == "イ" and r["(5)"] == pytest.approx(30.6)
    assert P.EARTH_194_3 == {"春分": "A", "夏至": "B", "秋分": "C", "冬至": "D"}


def test_p195_shadow():
    q = P.p195()
    assert q["1"].startswith("イ") and q["2"].startswith("イ") and q["3"] == "最も短い"
    assert q["4"] == {"春分": "ウ", "夏至": "ア"} and q["5"] == "イ" and q["6"] == ("夏至", "南中高度が高い")
    assert q["kinds"] == {"冬至": "南にふくらむ", "春分": "直線", "夏至": "北にふくらむ"}
    assert q["noon_read"] == pytest.approx(11 + 2 / 3, abs=0.06)             # 図の読み取り ≒ 11時40分
    # 棒の高さ1 のかげの長さ ＝ 1/tan(南中高度)。冬至 > 春分 > 夏至
    L = {n: 1 / math.tan(math.radians(culm(36, d))) for n, d in (("冬至", -EPS), ("春分", 0), ("夏至", EPS))}
    assert L["冬至"] > L["春分"] > L["夏至"]
    # 春分(直線)：かげの先は南北方向に一定
    tr = P.shadow_trace(0.0)
    assert max(p[0] for _, p in tr) - min(p[0] for _, p in tr) < 0.05 * tr[len(tr) // 2][1][0]


def test_p196():
    q = P.p196()
    assert q["1"] == ("イ 夏至", "ウ 秋分") and q["2_1"] == pytest.approx(90 - 36.4 + EPS)
    assert q["geom"]["culm"] == pytest.approx(q["2_1"], abs=1e-6)
    assert q["3"] == "イ" and q["4"][0] == "変化しない" and q["4"][2] == 12.0
    assert q["equator_autumn"]["culm"] == pytest.approx(90.0) and q["equator_autumn"]["rise_az"] == pytest.approx(90.0)


def test_k29_k30():
    q = P.k29()
    assert q["answer"].startswith("エ")
    assert q["longer"] == {"D→A": True, "A→B": True, "B→C": False, "C→D": False}
    for s, (sen, nah) in q["table"].items():
        d = {"春分": 0, "秋分": 0, "夏至": EPS, "冬至": -EPS}[s]
        assert sen == pytest.approx(daylen(38.3, d), abs=0.05) and nah == pytest.approx(daylen(26.2, d), abs=0.05)
    assert P.EARTH_197_1 == {"春分": "D", "夏至": "A", "秋分": "B", "冬至": "C"}
    q = P.k30()
    assert q["x"] == 30.0 and q["y"] == 75.0
    assert q["culm_equinox"] == {26: 64.0, 35: 55.0, 40: 50.0}
    assert q["mon2_1"] == "ウ" and q["mon2_2"].startswith("エ")
    assert q["overhead"] == {"春分・秋分": 0.0, "夏至": EPS, "冬至": -EPS}


def test_audit_rows_complete():
    rows = P.audit_rows()
    assert len(rows) >= 26 and all(len(r) == 4 for r in rows)


def test_registry_x1():
    import os
    ns = {}
    exec(open("scenes/astro/reg_x1.py", encoding="utf-8").read(), ns)
    ch = ns["CH_X1"]
    assert len(ch) == 27 and len({c for _, c in ch}) == 27
    assert all(os.path.exists(f) for f, _ in ch)
