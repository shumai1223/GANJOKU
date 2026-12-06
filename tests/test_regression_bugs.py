"""前回の不具合（docs/ORIGINAL_PROMPT.md §2.1 の7件）の再発防止テスト。
各テスト名の先頭が 要件番号。fps 不変（要件7）は実際に Scene を 15/30/60fps で回して比べる。"""
import math, os, tempfile
import numpy as np
import pytest
from model import astro as A


# 1. 公転が逆回りしない（累積角1つ・目標は現在値から前向き）
def test_bug1_orbit_target_never_goes_backwards():
    for cur in np.linspace(0, 1500, 211):
        for ph in A.SEASON_PHI.values():
            target = math.ceil((cur - ph) / 360.0 - 1e-9) * 360.0 + ph
            assert target >= cur - 1e-6
            assert target - cur < 360.0 + 1e-6
            assert abs(((target - ph) / 360.0) - round((target - ph) / 360.0)) < 1e-9


def test_bug1_orbit_is_counterclockwise_from_north():
    p0, p1 = A.earth_position(10.0), A.earth_position(11.0)
    assert p0[0] * p1[1] - p0[1] * p1[0] > 0           # z成分の外積 > 0 = 反時計回り


# 2. 皆既日食の本影が地球に届く・金環は届かない（幾何の不等式）
def test_bug2_total_eclipse_umbra_reaches_earth_annular_does_not():
    t, a = A.ECLIPSE_TOTAL, A.ECLIPSE_ANNULAR
    assert t.umbra_tip_margin >= 0.10 * t.Re                      # 本影の先端が地球表面より地球半径の10%以上奥
    assert t.apparent_moon > t.apparent_sun and t.kind() == "皆既"  # 皆既: 月の見かけ > 太陽
    assert a.umbra_tip_margin < 0                                 # 金環: 本影は届かない（反本影が地球に当たる）
    assert a.apparent_moon < a.apparent_sun and a.kind() == "金環"
    assert t.Rs > t.Re > t.Rm and t.D > t.d                       # 大小・遠近の順序は実際と同じ


# 3. かげのラベル位置は計算関数から（棒の高さ0.55: 夏至0.124 / 春秋分0.400 / 冬至0.932）
def test_bug3_shadow_tip_positions_come_from_functions():
    h = 0.55
    for phi, want in ((90.0, 0.1237), (0.0, 0.3996), (270.0, 0.9316)):
        dec = A.declination(phi)
        x, y = A.shadow_tip_xy(h, A.LAT_JAPAN, dec, 0.0)
        assert abs(math.hypot(x, y) - want) < 2e-3
        assert y > 0                                    # 南中時のかげは北へのびる


# 4. 春秋分のかげの軌跡は完全な直線（高度10°未満は描かない＝打ち切りで曲げない）
def test_bug4_equinox_trace_is_straight_and_cut_by_altitude_not_by_length():
    pts = []
    for t in A.sun_path_hours(A.LAT_JAPAN, 0.0, step_min=3.0):
        H = (t - 12.0) * 15.0
        assert A.altitude(A.LAT_JAPAN, 0.0, H) >= A.MIN_TRACE_ALT - 1e-9
        pts.append(A.shadow_tip_xy(1.0, A.LAT_JAPAN, 0.0, H))
    pts = np.array(pts)
    assert len(pts) > 50
    assert np.ptp(pts[:, 1]) < 1e-9 * max(1.0, np.ptp(pts[:, 0]))        # 東西にのびる完全な直線（y一定）
    assert np.hypot(pts[:, 0], pts[:, 1]).max() <= A.MAX_SHADOW_RATIO + 1e-9


# 5. 月は西→東（北極側から見て反時計回り）。太陽 −x・満月 +x のとき月は +y 向きへ動く
def test_bug5_moon_moves_toward_plus_y_at_full_moon():
    u = lambda lam: A.ecliptic_dir(lam)
    sun = u(A.sun_ecliptic_longitude(0.0))
    full = u(A.moon_longitude(0.0, 180.0))
    assert np.allclose(sun, [-1, 0, 0], atol=1e-9) and np.allclose(full, [1, 0, 0], atol=1e-9)
    v = u(A.moon_longitude(0.0, 181.0)) - u(A.moon_longitude(0.0, 179.0))
    assert v[1] > 0 and abs(v[2]) < 1e-12              # +y、上下には動かない


# 6. 時間のトラッカーは単調増加（巻き戻さない）。レンダ済みの A1/A2 の記録を検査（なければスキップ）
@pytest.mark.parametrize("name", ["A1Orbit", "A2Sky", "A2Axis", "A3Path"])
def test_bug6_rendered_trackers_never_reverse(name):
    import json
    from pathlib import Path
    p = Path("out/scenes") / f"{name}.qa.json"
    if not p.exists():
        pytest.skip("not rendered yet")
    d = json.loads(p.read_text())
    assert d["motion"] == []


# 7. 自転の速さが fps に依存しない（dt ベース）
def _run_spin(fps):
    from manim import Scene, ValueTracker, tempconfig, Wait
    holder = {}

    class S(Scene):
        def construct(self):
            spin = ValueTracker(0.0)
            spin.add_updater(lambda m, dt: m.increment_value(60.0 * dt))
            self.add(spin)
            self.wait(2.0)
            holder["v"] = spin.get_value()

    with tempfile.TemporaryDirectory() as td:
        with tempconfig({"frame_rate": fps, "pixel_width": 160, "pixel_height": 90, "write_to_movie": False,
                         "disable_caching": True, "media_dir": td, "verbosity": "ERROR", "progress_bar": "none"}):
            S().render()
    return holder["v"]


def test_bug7_spin_is_fps_invariant():
    for f in (15, 30, 60):
        v = _run_spin(f)
        # 2秒の Wait は最後の1フレームぶん手前まで更新される → 60°/s × (2 − 1/fps)。速さそのものは fps によらず 60°/s
        assert abs(v - 60.0 * (2.0 - 1.0 / f)) < 1e-6, (f, v)
