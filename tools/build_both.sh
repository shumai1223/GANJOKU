#!/bin/bash
# 物理・化学をまとめて 1080p/30fps で書き出す（キャッシュ済みのシーンは再利用）
cd "$(dirname "$0")/.."
P=/opt/venv/bin/python
$P tools/build.py physics --jobs 2 > out/build_physics.log 2>&1 & p1=$!
$P tools/build.py chem --jobs 2 > out/build_chem.log 2>&1 & p2=$!
wait $p1; r1=$?; wait $p2; r2=$?
echo "physics=$r1 chem=$r2" > out/build_both.done
