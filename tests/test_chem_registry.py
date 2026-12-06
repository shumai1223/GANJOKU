"""化学シーンの登録に抜けがないか（レンダリングせずに調べる）。"""
import importlib.util
from pathlib import Path
from scenes.chem.registry import CHAPTERS

ROOT = Path(__file__).resolve().parent.parent


def _load(path):
    spec = importlib.util.spec_from_file_location("m_" + Path(path).stem, ROOT / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_all_registered_scenes_exist_and_unique():
    names = []
    for ch in CHAPTERS:
        for f, c in ch["scenes"]:
            assert (ROOT / f).exists(), f
            assert hasattr(_load(f), c), (f, c)
            names.append(c)
    assert len(names) == len(set(names))
    assert len(CHAPTERS) == 6


def test_split_scenes_cover_every_sub_once():
    """A/B に分けたシーンは、sub の範囲が重ならず、すき間もないこと。"""
    pairs = {}
    for ch in CHAPTERS:
        for f, c in ch["scenes"]:
            if c[-1] in "ab" and c[:-1] + "b" == c[:-1] + c[-1] or c[-1] == "a":
                pass
            cls = getattr(_load(f), c)
            if cls.SUB_RANGE != (0, 10 ** 6):
                pairs.setdefault((f, c.rstrip("ab")), []).append(cls.SUB_RANGE)
    assert pairs
    for key, rs in pairs.items():
        rs = sorted(rs)
        assert len(rs) == 2 and rs[0][0] == 0 and rs[0][1] == rs[1][0] and rs[1][1] >= 90, (key, rs)
