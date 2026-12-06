"""天体 問題解説2D（前半：公転と星座・太陽の年周運動・角度の計算・季節と地軸・南中高度とかげ・透明半球と昼の長さ。資料 p.184〜197）のシーン登録。
CH_X1 = [(シーンファイル, クラス名), ...]  章の順（コーディネータ指定）。章内は資料のページ順。
章の並びの注意: 章1〜2は p184〜187、章3は課題27・28(p188-189)、章4は p190-193(練習2)・p194(練習3)、
章5は p194(練習4)〜p195、章6は p193(練習1)・p196〜197。ページ順と完全には一致しない（COVERAGE_astro_x1.md 参照）。"""

CH_X1 = [
    # ---- 章1 公転と星座の問題：p.184 基本演習① / p.185 練習1〜3
    ("scenes/astro/probs_x1_p184a.py", "ProbsX1P184A"),
    ("scenes/astro/probs_x1_p185a.py", "ProbsX1P185A"),
    ("scenes/astro/probs_x1_p185b.py", "ProbsX1P185B"),
    ("scenes/astro/probs_x1_p185c.py", "ProbsX1P185C"),
    # ---- 章2 太陽の年周運動と黄道：p.184 基本演習② / p.186 練習4・5 / p.187 練習6
    ("scenes/astro/probs_x1_p184b.py", "ProbsX1P184B"),
    ("scenes/astro/probs_x1_p186a.py", "ProbsX1P186A"),
    ("scenes/astro/probs_x1_p186b.py", "ProbsX1P186B"),
    ("scenes/astro/probs_x1_p187.py", "ProbsX1P187"),
    # ---- 章3 角度の計算：p.188 課題27 / p.189 課題28
    ("scenes/astro/probs_x1_k27a.py", "ProbsX1K27A"),
    ("scenes/astro/probs_x1_k27b.py", "ProbsX1K27B"),
    ("scenes/astro/probs_x1_k28a.py", "ProbsX1K28A"),
    ("scenes/astro/probs_x1_k28b.py", "ProbsX1K28B"),
    # ---- 章4 季節と地軸の問題：p.190 ▼1〜5 / p.191 ▼6〜8 / p.192 基本演習 / p.193 練習2 / p.194 練習3
    ("scenes/astro/probs_x1_s190.py", "ProbsX1S190"),
    ("scenes/astro/probs_x1_s191.py", "ProbsX1S191"),
    ("scenes/astro/probs_x1_p192a.py", "ProbsX1P192A"),
    ("scenes/astro/probs_x1_p192b.py", "ProbsX1P192B"),
    ("scenes/astro/probs_x1_p193b.py", "ProbsX1P193B"),
    ("scenes/astro/probs_x1_p194a.py", "ProbsX1P194A"),
    # ---- 章5 南中高度とかげ：p.194 練習4 / p.195 練習5
    ("scenes/astro/probs_x1_p194b.py", "ProbsX1P194B"),
    ("scenes/astro/probs_x1_p195a.py", "ProbsX1P195A"),
    ("scenes/astro/probs_x1_p195b.py", "ProbsX1P195B"),
    # ---- 章6 透明半球と昼の長さ：p.193 練習1 / p.196 練習6 / p.197 課題29・30
    ("scenes/astro/probs_x1_p193a.py", "ProbsX1P193A"),
    ("scenes/astro/probs_x1_p196a.py", "ProbsX1P196A"),
    ("scenes/astro/probs_x1_p196b.py", "ProbsX1P196B"),
    ("scenes/astro/probs_x1_k29.py", "ProbsX1K29"),
    ("scenes/astro/probs_x1_k30a.py", "ProbsX1K30A"),
    ("scenes/astro/probs_x1_k30b.py", "ProbsX1K30B"),
]
