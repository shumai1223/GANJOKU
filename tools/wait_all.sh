#!/bin/bash
# 概念シーン・x2・x1 の1080pレンダ全部が終わるまで待つ
cd /home/user/GANJOKU
while pgrep -f 'render_astro_concepts.sh|render_list.py' >/dev/null || pgrep -f 'kill -0 5675' >/dev/null; do sleep 20; done
echo ALLDONE
