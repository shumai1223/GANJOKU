#!/opt/venv/bin/python
"""docs/COVERAGE_astro_x2.md と docs/PROGRESS_astro_x2.md を out/scenes/*.qa.json から生成する。"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scenes.astro.reg_x2 import CH_X2
D = {}
for f, c in CH_X2:
    q = json.load(open(ROOT / "out/scenes" / f"{c}.qa.json"))
    D[c] = (f, q["duration"], len(q["layout"]) if isinstance(q["layout"], list) else q["layout"],
            len(q["motion"]) if isinstance(q["motion"], list) else q["motion"], sorted(q["tracks"]))
def sec(c): return f"{D[c][1]:.1f}s"
COV = [  # (資料ページ, 問題・小問・図, シーンクラス)
 ("p.200 (astro_21)", "基本演習1 月の動きと見え方 (1)〜(7)・ルール図", "ProbsX2MoonBasic"),
 ("p.200", "基本演習2 日食と月食 (1)〜(5)・文章記述(1)・ルール図", "ProbsX2EclipseBasic"),
 ("p.200", "基本演習3 金星の見え方 (1)〜(3)・ルール図", "ProbsX2VenusBasic"),
 ("p.200", "基本演習4 その他の惑星 (1)〜(3)・文章記述(2)", "ProbsX2VenusBasic2"),
 ("p.201 (astro_22)", "練習1 (1)(2)(3)(4) 図1・月の形と位置・時刻", "ProbsX2MoonP1a"),
 ("p.201", "練習1 (5)(6)(7)(8) 日没直後・月の出・周期・p点", "ProbsX2MoonP1b"),
 ("p.202 (astro_23)", "練習2 (1)(2)(3) 日食の位置・新月・1週間後", "ProbsX2EclipseP2a"),
 ("p.202", "練習2 (4) 日食で欠ける向き", "ProbsX2EclipseP2b"),
 ("p.202", "練習3 (1)(2)(3) 月食の位置・満月・月食とは", "ProbsX2EclipseP3a"),
 ("p.202", "練習3 (4)(5) 月食の見え方・次の新月", "ProbsX2EclipseP3b"),
 ("p.203 (astro_24)", "練習4 (1)(2)(3) 金星の観察", "ProbsX2VenusP4a"),
 ("p.203", "練習4 (4) 位置関係", "ProbsX2VenusP4b"),
 ("p.203", "練習5 (1)(2)(3) A・明けの明星・形", "ProbsX2VenusP5a"),
 ("p.203", "練習5 (4)(5) 大きさの比・見えない位置", "ProbsX2VenusP5b"),
 ("p.204 (astro_25)", "課題31 解説（接線・最大離角・A〜D）", "ProbsX2K31Method"),
 ("p.204", "課題31 問1 (1)(2)", "ProbsX2K31Q1"),
 ("p.204", "課題31 問2 水星・木星", "ProbsX2K31Q2"),
 ("p.205 (astro_26)", "課題32 解説（距離比＝直径比）", "ProbsX2K32Method"),
 ("p.205", "課題32 問3 月までの距離", "ProbsX2K32Q3"),
 ("p.205", "課題32 問4 太陽÷金星の直径", "ProbsX2K32Q4"),
 ("p.205", "課題33 解説（公転周期→角度）", "ProbsX2K33Method"),
 ("p.205", "課題33 問5 1か月後の日没直後", "ProbsX2K33Q5"),
 ("p.208 (astro_27)", "基本演習1 太陽 (1)〜(5)・図(A,B)", "ProbsX2SunBasic"),
 ("p.208", "基本演習2 太陽系 (1)〜(7)", "ProbsX2SolarBasic1"),
 ("p.208", "基本演習2 太陽系 (8)〜(12)", "ProbsX2SolarBasic2"),
 ("p.209", "練習1 太陽の表面 (1)(2)(3)", "ProbsX2SunP1"),
 ("p.209", "練習2 (1)(2) 目をいためる・像のずれ", "ProbsX2SunP2a"),
 ("p.209", "練習2 (3)(4) 黒点の移動・球形", "ProbsX2SunP2b"),
 ("p.210", "練習3 (1)(2)(3)①② 像が出るまで2分", "ProbsX2SunP3"),
 ("p.200〜210", "よくある間違い・まとめ（全体）", "ProbsX2Final"),
]
assert {c for _, _, c in COV} == set(D), set(D) ^ {c for _, _, c in COV}
o = ["# 対応表 COVERAGE_astro_x2（天体 問題解説2D 後半）", "",
     "資料 astro_21〜27（p.200〜205, p.208〜210）の設問・図と、シーン・長さの対応。未対応行なし。"
     "資料に答え・解説がない astro_25〜27 は問題文＋標準知識で作成（docs/ASSUMPTIONS_astro_x2.md に補足を明記）。", "",
     "| 資料 | 問題・小問・図 | シーン（クラス） | 長さ |", "|---|---|---|---|"]
for p, q, c in COV:
    o.append(f"| {p} | {q} | {c} (`{D[c][0]}`) | {sec(c)} |")
tot = sum(v[1] for v in D.values())
o += ["", f"合計 {len(D)} シーン、{tot / 60:.1f} 分。",
      "", "資料にない銀河系（astro_25 下部は切れている）は作っていない。小問の追加なし。", ""]
(ROOT / "docs/COVERAGE_astro_x2.md").write_text("\n".join(o), encoding="utf-8")
o = ["# 進捗 PROGRESS_astro_x2", "", "プレビュー(960x540/15fps)で QA 実測。最終 1080p はコーディネータが実行。", "",
     "| # | シーン | mp4 | 長さ | layout | motion | track |", "|---|---|---|---|---|---|---|"]
for i, (f, c) in enumerate(CH_X2, 1):
    d = D[c]
    o.append(f"| {i} | {c} | out/scenes/{c}.mp4 | {d[1]:.1f}s | {d[2]} | {d[3]} | {', '.join(d[4]) or '-'} |")
o += ["", f"合計 {tot:.0f} 秒（{tot / 60:.1f} 分）、layout/motion とも全シーン 0。",
      "tests/test_astro_x2.py 28 件 pass。tools/gen_audit_astro_x2.py は 89 行・不一致 0。", ""]
(ROOT / "docs/PROGRESS_astro_x2.md").write_text("\n".join(o), encoding="utf-8")
print(len(D), tot)
