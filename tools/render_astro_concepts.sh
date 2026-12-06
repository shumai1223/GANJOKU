#!/bin/bash
# 天体の概念3Dシーンを 1080p/30fps で順に書き出す（キャッシュ済みはスキップ）
cd "$(dirname "$0")/.."
P=/opt/venv/bin/python
for sc in "a1_orbit A1Orbit" "a2_sky A2Sky" "a2_axis A2Axis" "a3_path A3Path" "a3b_seasons A3bSeasons" "a4_moon A4Moon" "a4b_solar A4bSolar" "a4b_lunar A4bLunar" "a5_venus A5Venus" "a6_sun A6Sun"; do
  set -- $sc
  nice -n 8 $P tools/render.py scenes/astro/$1.py $2 --fps 30 --res 1920x1080 >> out/render_astro_concepts.log 2>&1
done
echo done > out/render_astro_concepts.done
