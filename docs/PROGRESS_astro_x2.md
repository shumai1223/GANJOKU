# 進捗 PROGRESS_astro_x2

プレビュー(960x540/15fps)で QA 実測。最終 1080p はコーディネータが実行。

| # | シーン | mp4 | 長さ | layout | motion | track |
|---|---|---|---|---|---|---|
| 1 | ProbsX2MoonBasic | out/scenes/ProbsX2MoonBasic.mp4 | 193.7s | 0 | 0 | moon_E |
| 2 | ProbsX2EclipseBasic | out/scenes/ProbsX2EclipseBasic.mp4 | 164.9s | 0 | 0 | - |
| 3 | ProbsX2VenusBasic | out/scenes/ProbsX2VenusBasic.mp4 | 107.1s | 0 | 0 | phi_venus |
| 4 | ProbsX2VenusBasic2 | out/scenes/ProbsX2VenusBasic2.mp4 | 95.0s | 0 | 0 | - |
| 5 | ProbsX2MoonP1a | out/scenes/ProbsX2MoonP1a.mp4 | 162.2s | 0 | 0 | moon_E |
| 6 | ProbsX2MoonP1b | out/scenes/ProbsX2MoonP1b.mp4 | 183.5s | 0 | 0 | moon_E, moon_E8 |
| 7 | ProbsX2EclipseP2a | out/scenes/ProbsX2EclipseP2a.mp4 | 108.0s | 0 | 0 | moon_E |
| 8 | ProbsX2EclipseP2b | out/scenes/ProbsX2EclipseP2b.mp4 | 69.3s | 0 | 0 | moon_x |
| 9 | ProbsX2EclipseP3a | out/scenes/ProbsX2EclipseP3a.mp4 | 83.8s | 0 | 0 | - |
| 10 | ProbsX2EclipseP3b | out/scenes/ProbsX2EclipseP3b.mp4 | 111.5s | 0 | 0 | moon_E |
| 11 | ProbsX2VenusP4a | out/scenes/ProbsX2VenusP4a.mp4 | 73.0s | 0 | 0 | drift |
| 12 | ProbsX2VenusP4b | out/scenes/ProbsX2VenusP4b.mp4 | 61.5s | 0 | 0 | - |
| 13 | ProbsX2VenusP5a | out/scenes/ProbsX2VenusP5a.mp4 | 98.2s | 0 | 0 | - |
| 14 | ProbsX2VenusP5b | out/scenes/ProbsX2VenusP5b.mp4 | 104.9s | 0 | 0 | phi_venus |
| 15 | ProbsX2K31Method | out/scenes/ProbsX2K31Method.mp4 | 55.6s | 0 | 0 | - |
| 16 | ProbsX2K31Q1 | out/scenes/ProbsX2K31Q1.mp4 | 80.3s | 0 | 0 | t_days |
| 17 | ProbsX2K31Q2 | out/scenes/ProbsX2K31Q2.mp4 | 61.3s | 0 | 0 | - |
| 18 | ProbsX2K32Method | out/scenes/ProbsX2K32Method.mp4 | 40.7s | 0 | 0 | - |
| 19 | ProbsX2K32Q3 | out/scenes/ProbsX2K32Q3.mp4 | 51.3s | 0 | 0 | - |
| 20 | ProbsX2K32Q4 | out/scenes/ProbsX2K32Q4.mp4 | 85.9s | 0 | 0 | - |
| 21 | ProbsX2K33Method | out/scenes/ProbsX2K33Method.mp4 | 118.3s | 0 | 0 | t1_years, t2_years, t3_years |
| 22 | ProbsX2K33Q5 | out/scenes/ProbsX2K33Q5.mp4 | 62.1s | 0 | 0 | t_month |
| 23 | ProbsX2SunBasic | out/scenes/ProbsX2SunBasic.mp4 | 102.5s | 0 | 0 | - |
| 24 | ProbsX2SolarBasic1 | out/scenes/ProbsX2SolarBasic1.mp4 | 133.0s | 0 | 0 | - |
| 25 | ProbsX2SolarBasic2 | out/scenes/ProbsX2SolarBasic2.mp4 | 110.1s | 0 | 0 | - |
| 26 | ProbsX2SunP1 | out/scenes/ProbsX2SunP1.mp4 | 79.1s | 0 | 0 | - |
| 27 | ProbsX2SunP2a | out/scenes/ProbsX2SunP2a.mp4 | 84.7s | 0 | 0 | drift |
| 28 | ProbsX2SunP2b | out/scenes/ProbsX2SunP2b.mp4 | 84.8s | 0 | 0 | sketch_no |
| 29 | ProbsX2SunP3 | out/scenes/ProbsX2SunP3.mp4 | 115.1s | 0 | 0 | minutes, shift1 |
| 30 | ProbsX2Final | out/scenes/ProbsX2Final.mp4 | 85.9s | 0 | 0 | - |

合計 2967 秒（49.5 分）、layout/motion とも全シーン 0。
tests/test_astro_x2.py 28 件 pass。tools/gen_audit_astro_x2.py は 89 行・不一致 0。
