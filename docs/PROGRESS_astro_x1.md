# 進捗 PROGRESS_astro_x1

プレビュー(960x540/15fps, SCI_NO_TTS=1)で QA 実測。最終 1080p はコーディネータが実行。mp4 は `out/scenes/`（プレビュー画質）。

| # | シーン | ファイル | mp4 | 長さ | layout | motion | track |
|---|---|---|---|---|---|---|---|
| 1 | ProbsX1P184A | scenes/astro/probs_x1_p184a.py | out/scenes/ProbsX1P184A.mp4 | 322.5s | 0 | 0 | sweep_1, sweep_2, sweep_3, sweep_4, sweep_5, bd_angle, sweep_6 |
| 2 | ProbsX1P185A | scenes/astro/probs_x1_p185a.py | out/scenes/ProbsX1P185A.mp4 | 142.9s | 0 | 0 | ori_H1, ori_H2, earth_theta |
| 3 | ProbsX1P185B | scenes/astro/probs_x1_p185b.py | out/scenes/ProbsX1P185B.mp4 | 122.5s | 0 | 0 | cas_month, cas_back, cas_c1, cas_c2 |
| 4 | ProbsX1P185C | scenes/astro/probs_x1_p185c.py | out/scenes/ProbsX1P185C.mp4 | 137.8s | 0 | 0 | - |
| 5 | ProbsX1P184B | scenes/astro/probs_x1_p184b.py | out/scenes/ProbsX1P184B.mp4 | 156.9s | 0 | 0 | earth_theta_b |
| 6 | ProbsX1P186A | scenes/astro/probs_x1_p186a.py | out/scenes/ProbsX1P186A.mp4 | 120.9s | 0 | 0 | cap_H, earth_theta_186 |
| 7 | ProbsX1P186B | scenes/astro/probs_x1_p186b.py | out/scenes/ProbsX1P186B.mp4 | 259.7s | 0 | 0 | sweep_1 |
| 8 | ProbsX1P187 | scenes/astro/probs_x1_p187.py | out/scenes/ProbsX1P187.mp4 | 241.4s | 0 | 0 | sweep_1, sweep_2 |
| 9 | ProbsX1K27A | scenes/astro/probs_x1_k27a.py | out/scenes/ProbsX1K27A.mp4 | 169.5s | 0 | 0 | ori_k27 |
| 10 | ProbsX1K27B | scenes/astro/probs_x1_k27b.py | out/scenes/ProbsX1K27B.mp4 | 229.1s | 0 | 0 | cas_k27_1, cas_k27_2, ori_k27_a, ori_k27_b, ori_k27_c, ori_k27_d |
| 11 | ProbsX1K28A | scenes/astro/probs_x1_k28a.py | out/scenes/ProbsX1K28A.mp4 | 158.1s | 0 | 0 | - |
| 12 | ProbsX1K28B | scenes/astro/probs_x1_k28b.py | out/scenes/ProbsX1K28B.mp4 | 200.4s | 0 | 0 | - |
| 13 | ProbsX1S190 | scenes/astro/probs_x1_s190.py | out/scenes/ProbsX1S190.mp4 | 186.5s | 0 | 0 | - |
| 14 | ProbsX1S191 | scenes/astro/probs_x1_s191.py | out/scenes/ProbsX1S191.mp4 | 187.3s | 0 | 0 | - |
| 15 | ProbsX1P192A | scenes/astro/probs_x1_p192a.py | out/scenes/ProbsX1P192A.mp4 | 260.0s | 0 | 0 | - |
| 16 | ProbsX1P192B | scenes/astro/probs_x1_p192b.py | out/scenes/ProbsX1P192B.mp4 | 227.9s | 0 | 0 | - |
| 17 | ProbsX1P193B | scenes/astro/probs_x1_p193b.py | out/scenes/ProbsX1P193B.mp4 | 169.9s | 0 | 0 | - |
| 18 | ProbsX1P194A | scenes/astro/probs_x1_p194a.py | out/scenes/ProbsX1P194A.mp4 | 225.5s | 0 | 0 | - |
| 19 | ProbsX1P194B | scenes/astro/probs_x1_p194b.py | out/scenes/ProbsX1P194B.mp4 | 232.5s | 0 | 0 | - |
| 20 | ProbsX1P195A | scenes/astro/probs_x1_p195a.py | out/scenes/ProbsX1P195A.mp4 | 172.0s | 0 | 0 | - |
| 21 | ProbsX1P195B | scenes/astro/probs_x1_p195b.py | out/scenes/ProbsX1P195B.mp4 | 239.7s | 0 | 0 | - |
| 22 | ProbsX1P193A | scenes/astro/probs_x1_p193a.py | out/scenes/ProbsX1P193A.mp4 | 206.2s | 0 | 0 | - |
| 23 | ProbsX1P196A | scenes/astro/probs_x1_p196a.py | out/scenes/ProbsX1P196A.mp4 | 102.6s | 0 | 0 | - |
| 24 | ProbsX1P196B | scenes/astro/probs_x1_p196b.py | out/scenes/ProbsX1P196B.mp4 | 268.7s | 0 | 0 | - |
| 25 | ProbsX1K29 | scenes/astro/probs_x1_k29.py | out/scenes/ProbsX1K29.mp4 | 121.7s | 0 | 0 | - |
| 26 | ProbsX1K30A | scenes/astro/probs_x1_k30a.py | out/scenes/ProbsX1K30A.mp4 | 107.2s | 0 | 0 | - |
| 27 | ProbsX1K30B | scenes/astro/probs_x1_k30b.py | out/scenes/ProbsX1K30B.mp4 | 162.5s | 0 | 0 | - |

合計 5132秒（85.5分）、全27本とも layout 0 / motion 0。

共有ファイル（lib/base.py, theme.py, text.py, problem.py, qa.py, tts.py, audit.py, gl3d.py, space.py）は未変更。追加した自前ファイルは `lib/astro2d_x1.py`, `lib/astro2d_flow_x1.py`, `model/astro_prob_x1.py`, `scenes/astro/probs_x1_*.py`, `scenes/astro/reg_x1.py`, `tests/test_astro_x1.py` と各docs。
