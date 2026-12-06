"""lib/phys_* の幾何の検査: ひもの長さが保存される／自由端の移動量 = 支えるひもの本数 × 物体の移動量。"""
import numpy as np
import pytest
from lib.phys_pulley import Rig
import model.physics as P


@pytest.mark.parametrize("kind,n,expect", [("fixed", 1, 1), ("movable", 1, 2), ("same", 2, 4), ("same", 3, 6),
                                           ("separate", 2, 4), ("separate", 3, 8)])
def test_rope_length_and_pull_ratio(kind, n, expect):
    rig = Rig(kind, n, s_max=0.3)
    L0 = rig.rope_lengths(0.0)
    for s in (0.05, 0.1, 0.2, 0.3):
        L = rig.rope_lengths(s)
        assert np.allclose(L, L0), (kind, n, s)
        assert abs(rig.free_drop(s) - expect * s) < 1e-9, (kind, n, s, rig.free_drop(s))
    assert rig.supports == expect


def test_rig_matches_model():
    assert Rig("same", 3).supports == 2 * 3 and P.combo_same_rope(1, 1, 3)["strands"] == Rig("same", 3).supports
    assert Rig("separate", 3).supports == P.combo_separate(1, 1, 3)["dist"]
    assert Rig("movable", 1).supports == P.pulley_movable(1, 1)["n"]


def test_pathsim_conserves_energy_and_rises_to_start_height():
    from lib.phys_energy import PathSim, smooth_path, arc_path
    import numpy as np
    # 谷型の経路: 左の頂点から出発して右の頂点（同じ高さ）で止まる（なめらか・摩擦なし）
    p = smooth_path(lambda x: 0.35 * x * x, -3, 3)
    s = PathSim(p, g=6.0, t_max=40)
    assert s.drift() < 5e-3
    # 最下点で運動エネルギーが最大、出発点と同じ高さで止まる
    ks = [s.UK(t)[1] for t in np.linspace(0, s.T, 200)]
    assert abs(max(ks) - s.E()) / s.E() < 0.02
    # ふりこ（円弧）: A→C→E、A と E は同じ高さ
    arc = arc_path((0, 0), 4.0, -0.9, 0.9)
    sa = PathSim(arc, g=6.0, y_base=-4.0, t_max=40)
    assert sa.drift() < 5e-3
    x, y, vx, vy = sa.at(sa.T)
    assert abs(y - arc[0, 1]) < 0.02 and abs(vx) < 0.3
    # 出発点と同じ高さの点で U が等しい（時間の前半と後半で対称）
    u_a, k_a = sa.UK(0.0)
    u_e, k_e = sa.UK(sa.T)
    assert abs(u_a - u_e) / u_a < 0.01


def test_pathsim_launch_straight_up_reaches_start_height():
    from lib.phys_energy import PathSim, smooth_path
    import numpy as np
    # 斜面を下り、底で曲がって D から真上へ: 最高点は出発の高さ（運動エネルギー 0）
    xs = np.linspace(0, 1, 300)
    # 4分円の底を作って終点の接線を鉛直にする
    R = 1.0
    th = np.linspace(-np.pi / 2, 0, 200)
    arc = np.stack([R * np.cos(th) + 4.0, R * np.sin(th) + 1.0], 1)       # 底(4,0)→右端(5,1) 接線は上向き
    line = np.stack([np.linspace(0, 4.0, 100), np.linspace(3.0, 0.0, 100)], 1)
    pts = np.vstack([line, arc[1:]])
    s = PathSim(pts, g=6.0, y_base=0.0, launch=True, t_max=60)
    x, y, vx, vy = s.at(s.T)
    assert s.drift() < 1e-2
    assert abs(y - 3.0) < 0.1       # 出発点と同じ高さまで届く
