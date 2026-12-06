import numpy as np, pytest
from model import astro as A, skydata as S


def test_celestial_pole_is_earth_axis():
    v = S.equ_to_world(0.0, 90.0)
    assert np.allclose(v, A.axis_vector(), atol=1e-9)


def test_vernal_equinox_point_direction():
    # RA=0,Dec=0 は黄経0°。方向は u(0)=(−1,0,0)
    v = S.equ_to_world(0.0, 0.0)
    assert np.allclose(v, A.ecliptic_dir(0), atol=1e-9)


def test_ecliptic_longitude_of_sun_matches_zodiac_model():
    # 春分で太陽はうお座(中心0°)の方向、冬至でいて座(270°)の方向
    for season, abbr in [("春分", "Psc"), ("夏至", "Gem"), ("秋分", "Vir"), ("冬至", "Sgr")]:
        lam = A.sun_ecliptic_longitude(A.SEASON_PHI[season])
        assert S.MODEL_CENTER_LON[abbr] == pytest.approx(lam)


def test_model_zodiac_equal_spacing():
    lons = sorted(S.MODEL_CENTER_LON.values())
    d = np.diff(lons + [lons[0] + 360])
    assert np.allclose(d, 30.0)


def test_zodiac_figures_are_centered_on_model_longitude():
    for a in S.ZODIAC:
        segs, verts, mags, shift = S.figure_world(a, model_zodiac=True)
        lam, beta = S.world_to_ecl(verts)
        diff = (S.circ_mean_deg(lam) - S.MODEL_CENTER_LON[a] + 180) % 360 - 180
        assert abs(diff) < 1.0, a
        assert abs(np.mean(beta)) < 40


def test_orion_is_where_it_should_be():
    # オリオン座(中心 RA≈5.6h, Dec≈0°) の黄経は約 85°（ふたご座の東隣、夏至の太陽の方向近く）
    v = S.figure_center("Ori")
    lam, beta = S.world_to_ecl(v)
    assert 70 < lam < 100 and abs(beta) < 20
