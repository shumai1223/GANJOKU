#!/opt/venv/bin/python
"""docs/COVERAGE_chem.md を生成する。
- 設問行：scenes/chem/*.py を ast で読み、self.sub(tag=…, kind=…) から「問題・小問 → シーン」を自動で拾う。
- 資料のページ・図の行：下の MANUAL に手で対応づけ（シーン名は registry に実在するものだけ許す）。
- 秒数：out/scenes/<Scene>.qa.json の duration（最終ビルドの mp4 でも同じ長さ）。
"""
import ast, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scenes.chem.registry import CHAPTERS

scene_chapter, scene_file = {}, {}
for ci, ch in enumerate(CHAPTERS, 1):
    for f, c in ch["scenes"]:
        scene_chapter[c] = (ci, ch["title"])
        scene_file[c] = ROOT / f


def secs(c):
    p = ROOT / "out" / "scenes" / f"{c}.qa.json"
    if p.exists():
        return round(json.load(open(p)).get("duration", 0))
    return None


def const(n):
    return n.value if isinstance(n, ast.Constant) else None


def parse(path):
    """{クラス名: (base, SUB_RANGE or None, [(kind, page, tag)])}"""
    tree = ast.parse(Path(path).read_text())
    out = {}
    for cl in [n for n in tree.body if isinstance(n, ast.ClassDef)]:
        K, subs, rng = {}, [], None
        for n in ast.walk(cl):
            if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
                if n.targets[0].id == "K" and isinstance(n.value, ast.Call):
                    K = {k.arg: const(k.value) for k in n.value.keywords}
                if n.targets[0].id == "SUB_RANGE" and isinstance(n.value, ast.Tuple):
                    rng = tuple(const(e) for e in n.value.elts)
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "sub":
                kw = {k.arg: const(k.value) for k in n.keywords if k.arg}
                subs.append((kw.get("kind") or K.get("kind"), kw.get("page") or K.get("page"), kw.get("tag")))
        base = cl.bases[0].id if cl.bases and isinstance(cl.bases[0], ast.Name) else None
        out[cl.name] = (base, rng, subs)
    return out


def questions():
    rows = []
    for c, path in scene_file.items():
        info = parse(path)
        base, rng, subs = info[c]
        if not subs and base in info:
            subs = info[base][2]
        if rng:
            subs = subs[rng[0]:rng[1]]
        for kind, page, tag in subs:
            if kind:
                rows.append((kind, page, tag, c))
    return rows


# 資料のページ・図・解説（手で対応づけ）。 (資料, 内容, [シーン...])
MANUAL = [
    ("PDF p.1", "表紙（課題の提出方法のメッセージ。学習内容なし）", ["C1Intro"]),
    ("PDF p.2", "酸・アルカリ演習【1】(1)(2) 定義（アレニウス／ブレンステッド・ローリー）", ["C1Suppl"]),
    ("PDF p.2", "酸・アルカリ演習【2】(例)(1)〜(15) 電離式・価数・強弱", ["C1Suppl"]),
    ("導入", "ゴール・水溶液の3つの性質（3ビーカー・BTB・H⁺とOH⁻）", ["C1Intro"]),
    ("p60", "基本演習1 酸・アルカリ水溶液（リトマス・Mg・BTB・PP・pH）", ["C1Indicators", "C1PhMg", "C1P60Aa", "C1P60Ab"]),
    ("p60", "基本演習2 電離・イオン・ろ紙の図", ["C1P60Ba", "C1P60Bb", "C2Migrate", "C2Litmus"]),
    ("p60", "図：ろ紙の上に pH 試験紙2枚＋塩酸ろ紙（左陰極・右陽極）", ["C2Migrate", "C2Litmus", "C1P60Bb"]),
    ("p61", "練習1 BTB・指示薬の表・ガラス棒", ["C1P61A", "C1P61B"]),
    ("p61", "練習2 電離式①〜⑥", ["C1P61B", "C2Formulas", "C2Ionize"]),
    ("p62", "練習3 実験1・2（リトマス紙のイオン移動の図）", ["C2P62A", "C2Litmus"]),
    ("p62", "練習4 BTB 寒天の図（A点 NaOH・B点 HCl）", ["C2P62B", "C2Btb"]),
    ("p63", "課題3 体積・濃さとイオン数（解説ボックス・図1〜3）", ["C5Conc", "C5P63A"]),
    ("p63", "課題4 Mg＋塩酸の水素の体積（グラフ・解説）", ["C5Mg", "C5P63B"]),
    ("p64–65", "解説「中和とイオン」：中和のしくみ（H⁺＋OH⁻→H₂O）", ["C3Intro", "C3Mechanism"]),
    ("p64–65", "解説：塩・結晶・反応式（NaCl・BaSO₄）", ["C3Salt", "C3Heat"]),
    ("p64–65", "解説：イオン数の変化・混ぜ合わせのグラフ", ["C4Count", "C4Ba", "C4Graph"]),
    ("p64–65", "こまごめピペット・Mg・加熱の操作", ["C3Pipette", "C3Mg", "C3Heat"]),
    ("p66", "基本演習（中和・塩・イオン）", ["C3P66A", "C3P66Ba", "C3P66Bb"]),
    ("p67", "練習1 NaOH＋HCl／練習2 中和と水素の発生", ["C3P67A", "C3P67B"]),
    ("p68", "練習3 中和とイオン数（試験管A〜D・図1〜3）", ["C4P68Aa", "C4P68Ab"]),
    ("p68", "練習4 沈殿ができる中和（表・BaSO₄）", ["C4P68B"]),
    ("p69", "練習5 中和と金属（P・Q・グラフ ア〜カ）", ["C4P69", "C4End"]),
    ("p70", "課題5 硫酸＋Ba(OH)₂・沈殿の質量グラフ", ["C5K5", "C5P70A", "C5P70B"]),
    ("p71", "課題6 体積比（図A・B）", ["C5K6", "C5P71a", "C5P71b"]),
    ("PDF 問98〜106", "要点整理・実験・演習（全9問ぶん）", ["C6Q98", "C6Q99a", "C6Q99b", "C6Q100", "C6Q101a", "C6Q101b", "C6Q102", "C6Q103", "C6Q104A", "C6Q104B", "C6Q105", "C6Q106"]),
    ("まとめ", "各章のまとめ・間違いやすい点", ["C1End", "C2End", "C3End", "C4End", "C5End", "C6End"]),
]


def main():
    lines = ["# 化学 COVERAGE（資料のページ・設問・図 → 章・シーン・秒数）", "",
             "秒数は 1 シーンの全体の長さ。シーン列が空の行は未完成（0 行であること）。",
             "自動生成：`tools/gen_coverage_chem.py`", ""]
    gaps = 0
    lines += ["## 設問（小問ごと）", "", "| 資料 | 問題 | 章 | シーン | 秒 |", "|---|---|---|---|---|"]
    for kind, page, tag, c in questions():
        ch = scene_chapter[c][0]
        s = secs(c)
        if s is None:
            gaps += 1
        lines.append(f"| {page} | {kind} {tag} | {ch} | {c} | {s if s is not None else '未'} |")
    lines += ["", "## 資料のページ・図・解説", "", "| 資料 | 内容 | 章 | シーン | 秒 |", "|---|---|---|---|---|"]
    for page, what, scs in MANUAL:
        scs = [x for x in scs if x in scene_chapter]
        if not scs:
            gaps += 1
        chs = sorted({scene_chapter[x][0] for x in scs})
        tot = [secs(x) for x in scs]
        lines.append(f"| {page} | {what} | {','.join(map(str, chs))} | {' / '.join(scs) or '（なし）'} | {' + '.join(str(t) if t is not None else '未' for t in tot)} |")
    lines += ["", f"## ギャップ（シーン無し・未レンダリング）: {gaps} 行", ""]
    out = ROOT / "docs" / "COVERAGE_chem.md"
    out.write_text("\n".join(lines) + "\n")
    print("wrote", out, "gaps", gaps)


main()
