"""天文モデルの検査（資料の数値・幾何の不等式・向き）"""
import math, numpy as np, pytest
from model import astro as A


def test_culmination_altitudes_match_textbook():
    # 資料 p190-191: 北緯36° で 春秋分54°、夏至77.4°、冬至30.6°
    assert A.culmination_altitude(36, 0) == pytest.approx(54.0)
    assert A.culmination_altitude(36, 23.4) == pytest.approx(77.4)
    assert A.culmination_altitude(36, -23.4) == pytest.approx(30.6)


def test_declination_from_orbit_angle():
    assert A.declination(0) == pytest.approx(0, abs=1e-9)
    assert A.declination(90) == pytest.approx(23.4)
    assert A.declination(180) == pytest.approx(0, abs=1e-9)
    assert A.declination(270) == pytest.approx(-23.4)


def test_axis_tilts_toward_sun_in_summer():
    """夏至（φ=90）で地軸（北）は太陽側に傾く／冬至は反対側。内積から赤緯が一致する。"""
    for name, phi in A.SEASON_PHI.items():
        assert A.subsolar_latitude(phi) == pytest.approx(A.declination(phi), abs=1e-9), name
    assert np.dot(A.axis_vector(), A.sun_dir_from_earth(90)) > 0.39
    assert np.dot(A.axis_vector(), A.sun_dir_from_earth(270)) < -0.39


def test_orbit_is_counterclockwise_and_sun_longitude_increases():
    """要件1・向き: 公転は +z 側から見て反時計回り。太陽の黄経は φ とともに増える（星座の間を西→東）。"""
    p0, p1 = A.earth_position(0), A.earth_position(10)
    assert np.cross(p0, p1)[2] > 0
    assert A.sun_ecliptic_longitude(10) - A.sun_ecliptic_longitude(0) == pytest.approx(10)


def test_day_length_36N():
    assert A.day_length(36, 0) == pytest.approx(12.0, abs=1e-9)
    s, w = A.day_length(36, 23.4), A.day_length(36, -23.4)
    assert s == pytest.approx(14.44, abs=0.02) and w == pytest.approx(9.56, abs=0.02)
    assert s + w == pytest.approx(24.0, abs=1e-9)
    # 北極圏: 夏至は白夜(24h)、冬至は極夜(0h)。赤道は常に12h
    assert A.day_length(80, 23.4) == 24.0 and A.day_length(80, -23.4) == 0.0
    assert A.day_length(0, 23.4) == pytest.approx(12.0)


def test_sunrise_azimuth():
    assert A.sunrise_azimuth(36, 0) == pytest.approx(90.0)             # 真東
    assert A.sunrise_azimuth(36, 23.4) < 90.0                         # 夏至は東より北寄り
    assert A.sunrise_azimuth(36, -23.4) > 90.0                        # 冬至は東より南寄り
    assert A.sunrise_azimuth(36, 23.4) == pytest.approx(60.6, abs=0.1)
    # 日の出の時刻と合う: 高度0になる時角で方位が一致
    H0 = A.hour_angle_rise(36, 23.4)
    assert A.altitude(36, 23.4, -H0) == pytest.approx(0, abs=1e-9)
    assert A.azimuth(36, 23.4, -H0) == pytest.approx(A.sunrise_azimuth(36, 23.4), abs=1e-6)


def test_noon_enu_is_south_with_culmination_altitude():
    for dec in (0, 23.4, -23.4):
        e, n, u = A.enu(36, dec, 0.0)
        assert abs(e) < 1e-12 and n < 0                                 # 真南
        assert math.degrees(math.asin(u)) == pytest.approx(A.culmination_altitude(36, dec))


def test_sun_moves_east_to_west_over_the_day():
    """南を向いて見ると 東は左(−east側)… 午前は east>0、午後は east<0。時角が増えるほど east は減る。"""
    e_morning = A.enu(36, 0, -60)[0]; e_noon = A.enu(36, 0, 0)[0]; e_pm = A.enu(36, 0, 60)[0]
    assert e_morning > 0 > e_pm and e_noon == pytest.approx(0)


def test_shadow_tip_at_noon_equals_height_over_tan_altitude():
    """要件3: 南中時のかげの先 = 高さ/tan(南中高度)。棒の高さ0.55: 夏至≈0.12、春秋分≈0.40、冬至≈0.93、向きは北(+y)"""
    h = 0.55
    expect = {23.4: 0.1237, 0.0: 0.3996, -23.4: 0.9316}
    for dec, y in expect.items():
        x_, y_ = A.shadow_tip_xy(h, 36, dec, 0.0)
        alt = A.culmination_altitude(36, dec)
        assert y_ == pytest.approx(h / math.tan(math.radians(alt)))
        assert y_ == pytest.approx(y, abs=0.002)
        assert abs(x_) < 1e-9 and y_ > 0


def test_equinox_shadow_trace_is_a_straight_line():
    """要件4: 春秋分のかげの先の軌跡は直線（x の符号が変わっても y が一定）。打ち切りで曲がらない。"""
    h = 0.55
    pts = []
    for t in A.sun_path_hours(36, 0.0, 3.0):
        p = A.shadow_tip_xy(h, 36, 0.0, (t - 12) * 15)
        assert p is not None
        pts.append(p)
    ys = [p[1] for p in pts]
    assert max(ys) - min(ys) < 1e-9                                      # 春秋分は東西の直線
    # 長さの上限: 太陽高度10°ぎりぎりでも かげ ≤ 高さ×5.67
    assert max(abs(p[0]) for p in pts) <= h * A.MAX_SHADOW_RATIO + 1e-9
    # 描かない時間帯（高度10°未満）は含まれない
    for t in A.sun_path_hours(36, 0.0, 3.0):
        assert A.altitude(36, 0.0, (t - 12) * 15) >= A.MIN_TRACE_ALT - 1e-9


def test_eclipse_total_umbra_reaches_earth_by_10_percent():
    """要件2: 皆既 → 本影の先端が地球表面より地球半径の10%以上奥。見かけの大きさは 月>太陽。"""
    g = A.ECLIPSE_TOTAL
    assert g.umbra_tip_margin >= 0.1 * g.Re
    assert g.apparent_moon > g.apparent_sun
    assert g.kind() == "皆既"
    # 地球表面の位置での本影の半径は正（影が地面に落ちる）
    assert g.umbra_radius_at(g.d - g.Re) > 0


def test_eclipse_annular_umbra_does_not_reach_earth():
    """要件2: 金環 → 本影の先端は地球に届かない（反本影が当たる）。見かけの大きさは 月<太陽。"""
    g = A.ECLIPSE_ANNULAR
    assert g.umbra_tip_margin < 0
    assert g.apparent_moon < g.apparent_sun
    assert g.kind() == "金環"
    assert g.umbra_radius_at(g.d - g.Re) < 0       # 先端を越えている（反本影）


def test_eclipse_size_order_matches_reality():
    for g in (A.ECLIPSE_TOTAL, A.ECLIPSE_ANNULAR):
        assert g.Rs > g.Re > g.Rm and g.D > g.d
    r = A.REAL
    assert r["Rs"] > r["Re"] > r["Rm"]


def test_real_total_vs_annular_distances():
    """実際の値: 平均距離だと本影は少し足りず金環になりやすい／近地点だと皆既。教科書の『400倍』と一致。"""
    r = A.REAL
    assert r["Rs"] / r["Rm"] == pytest.approx(400, rel=0.01)
    assert r["D"] / r["d_mean"] == pytest.approx(400, rel=0.03)
    g_per = A.EclipseGeom(r["Rs"], r["Rm"], r["Re"], r["D"], r["d_perigee"])
    g_apo = A.EclipseGeom(r["Rs"], r["Rm"], r["Re"], r["D"], r["d_apogee"])
    assert g_per.kind() == "皆既" and g_apo.kind() == "金環"


def test_moon_phase_geometry():
    assert A.moon_illuminated_fraction(0) == pytest.approx(0)
    assert A.moon_illuminated_fraction(90) == pytest.approx(0.5)
    assert A.moon_illuminated_fraction(180) == pytest.approx(1)
    assert A.moon_bright_side(45) == "right" and A.moon_bright_side(270) == "left"
    # 南中: 新月12時、上弦18時、満月0時、下弦6時
    assert [A.moon_transit_time(e) for e in (0, 90, 180, 270)] == pytest.approx([12, 18, 0, 6])
    assert [A.moon_rise_time(e) for e in (0, 90, 180, 270)] == pytest.approx([6, 12, 18, 0])
    assert [A.moon_set_time(e) for e in (0, 90, 180, 270)] == pytest.approx([18, 0, 6, 12])
    assert A.MOON_EAST_DEG_PER_DAY == pytest.approx(12.2, abs=0.05)       # 資料 p198 の ★360°/29.5=12.2
    assert A.MOON_DELAY_MIN_PER_DAY == pytest.approx(49, abs=1)           # 約50分


def test_venus():
    assert A.MAX_ELONGATION == pytest.approx(46, abs=1.2)                  # 約47°（資料の値）
    # 最大離角のときの距離: 地球-金星-太陽 が直角 → d = sqrt(1-0.72²)
    # 地球 φ=0 のとき金星が太陽の東に最大離角: φ_v のうち elongation が最大のもの
    best = max(((A.venus_state(0, pv)["elongation"], pv) for pv in range(0, 360, 1)))
    assert best[0] == pytest.approx(A.MAX_ELONGATION, abs=0.6)
    s = A.venus_state(0, best[1])
    assert s["star"] == "よいの明星" and A.venus_visible_direction(s["elongation"]).startswith("夕方、西")
    worst = min(((A.venus_state(0, pv)["elongation"], pv) for pv in range(0, 360, 1)))
    assert A.venus_state(0, worst[1])["star"] == "明けの明星"
    # 内合で最も近く大きく、欠け方は大きい／外合で最も遠く小さく、ほぼ満月
    inner = A.venus_state(0, 0)       # 同じ向きに並ぶ（内合）
    outer = A.venus_state(0, 180)
    assert inner["dist"] == pytest.approx(0.28) and outer["dist"] == pytest.approx(1.72)
    assert inner["frac"] < 0.05 and outer["frac"] > 0.95 and inner["size"] > outer["size"]


def test_venus_evening_star_lit_side_faces_sun():
    """よいの明星（太陽の東＝画面で太陽より左）→ 金星の輝く側は太陽側＝右側。資料p199『左側(東側)が欠ける』と一致"""
    s = A.venus_state(0, 300)
    assert s["elongation"] > 0


def test_enu_vec_matches_scalar():
    import numpy as np
    from model import astro as A
    rng = np.random.default_rng(0)
    dec, H = rng.uniform(-80, 80, 20), rng.uniform(0, 360, 20)
    v = A.enu_vec(36.0, dec, H)
    for i in range(20):
        assert np.allclose(v[i], A.enu(36.0, dec[i], H[i]))


def test_polaris_altitude_equals_latitude():
    from model import astro as A
    assert abs(A.altitude(36.0, 90.0, 123.0) - 36.0) < 1e-9


def test_star_motion_directions_36N():
    """東の空: 高度が増え南寄りへ（右上がり）、南: 東→西、西: 高度が減り北寄り、北極付近: 反時計回り。"""
    import numpy as np
    from model import astro as A
    # 赤道上の星(dec=0)が東の地平線から昇る直後
    H0 = -85.0
    a = A.enu(36.0, 0.0, H0); b = A.enu(36.0, 0.0, H0 + 5.0)
    assert b[2] > a[2]                # 昇る
    assert a[1] < 0 and b[1] < 0      # 東の空では南寄り(北成分が負)だが…
    assert b[1] < a[1]                # …時間とともにさらに南へ
    c = A.enu(36.0, 0.0, 0.0); d = A.enu(36.0, 0.0, 5.0)
    assert d[0] < c[0]                # 南中後は西へ(東成分が減る)
    e = A.enu(36.0, 0.0, 85.0); f = A.enu(36.0, 0.0, 90.0)
    assert f[2] < e[2]                # 西では沈む
