# AUTHORING.md — シーンの書き方（物理・化学担当向けの手引き）

依頼の原文は `docs/ORIGINAL_PROMPT.md`。**第2章・第3章・第5章・第6章・第8章は必読**。規約は `docs/CONVENTIONS.md`。

## 0. 環境（すでに整っている。入れ直さない）
- Python は必ず `/opt/venv/bin/python`（manim 0.22.1, numpy, scipy, sympy, pytest, pydub, edge-tts 入り）。LaTeX（MathTex）・Noto Sans CJK JP・ffmpeg あり。GPUなし・4コア。
- 日本語ナレーション: edge-tts（`lib/tts.py`）。ネットワーク経由なので、同じ文章はキャッシュされる。環境変数 `SCI_NO_TTS=1` で無音テスト（長さは1文字0.15秒と仮定）。
- **レンダリングは同時に1プロセスだけ**（他の担当と4コアを分け合う）。必ず `nice -n 10 /opt/venv/bin/python tools/render.py ...` で動かす。

## 1. 1シーン = 1クラス = 1ファイル（200行以内目安）
```python
from manim import *
from lib.base import SciScene
from lib.problem import ProblemKit
from lib import theme as th
from lib.text import T, M, Tex, Title, lines

class P1Work(SciScene, ProblemKit):
    def construct(self):
        self.chapter_card("物理 第1章", "仕事", "今日のゴール：仕事を式で求められる", narration="…")
        self.say("字幕と同じ文を読み上げます。")   # ノンブロッキング。長さ(秒)を返す
        self.play(FadeIn(x))                          # 音声と同時に進む
        self.sync()                                   # 音声が終わるまで待つ（字幕も消える）
        self.speak("say→短いアニメ→sync を1行で", None, FadeIn(y))
        self.think(7, prompt="では、少し考えてみましょう。")   # 考える間（5〜10秒）
```
- 文字は **必ず `T()`（和文）／`M()`（上付き下付きマークアップ H<sub>2</sub>O）／`Tex()`（数式）** で作る。サイズ下限は自動チェック。`Text(...)` や `MathTex(...)` を直接使わない。
- `say(text, reading=None)`: 字幕は `text`（**48字以内**。数字は算用数字で書いてよい）、読み上げは `reading`（数式・単位・英字は読み仮名にする：`reading="エムジーエイチ"`、`"2ニュートン"`は「にニュートン」と読まれるので数字が心配なら漢数字・かなに）。**字幕と音声は同じ内容**にする。
- 語り口は一歩下がった自然な言い方（「〜です」「〜ましょう」「〜になるんですね」）。「〜が起きた。」のような不自然な断定調は避ける。
- 1画面1メッセージ。本文は最大2行。文字を詰め込まない。グロー禁止。
- 画面の文字・図は **字幕帯（y<−2.55）に入れない**。左カラム x∈[−6.9,−0.3] に文と式、右カラム x∈[0.3,6.9] に図、見出しは y=3.5。
- 問題は「問題提示 → `think()` → 解説（途中式を1行ずつ・単位を落とさない）→ `answer_box()`」。`lib/problem.py` の `Column.push()` で式を積む。
- 章の構成は 今日のゴール → なぜそうなるか（図で理解）→ ルールを1行 → 例題 → よくある間違い（×の例）→ まとめ。

## 2. 数値は model/ から
- 数値・答え・ラベル位置は `model/physics.py`（または `model/chem.py`）に関数として置き、docstring に導出式を書く。シーンに手打ちの数値を置かない（見た目の微調整は `lib/theme.py` か各ファイル冒頭の定数）。
- 力の矢印・グラフ・棒グラフは **model の値から** 長さ・高さを出す。縮尺（例「1 N = 0.4 単位」）を画面にも出す。
- `fractions.Fraction` / `sympy` で再計算した結果を `docs/answers_audit_<phys|chem>.md` に表（問題番号／式／答え／資料のページ）で残す。**資料の設問に答えは載っていない**ので、教科書との照合ではなく、資料の図・表・文から独立に解いた結果を残す。曖昧な設問は ASSUMPTIONS（担当ファイル）に解釈を書く。
- pytest（`tests/test_<domain>_*.py`）で model の答えを assert する。

## 3. 検査（レンダリングのたびに自動で走る）
`render.py` が `out/scenes/<Scene>.qa.json` を出す。`layout`（文字の重なり・画面外・線が文字を横切る・小さすぎる文字）と `motion`（逆戻り）が **空** であること。
- 物理量の時間変化は `ValueTracker` を `self.track("名前", tracker, "inc")` で登録し、累積値で動かす。巻き戻し禁止。`UpdateFromAlphaFunc` / updater の `dt` を使い、フレーム数に依存させない。
- 意図的な重なり（色チップの上の文字など）だけ `obj.qa_allow = True` を付ける。理由をコメントに書く。

## 4. 目で見る（必須）
`/opt/venv/bin/python tools/contact.py out/scenes/X.mp4 /tmp/x.png --n 12 --cols 3 --width 640` でコンタクトシートを作り、**画像を Read して自分の目で確認する**。画像を見ずに「確認した」と書くのは禁止。直したらもう一度見る。

## 5. 納品
- 担当ドメインの章ごとに `scenes/<domain>/registry.py` に `CHAPTERS = [{"title": "1 仕事", "scenes": [("scenes/physics/p1_work.py", "P1Work"), ...]}, ...]` を書く（連結ツールが読む）。
- 各シーンのレンダリング済み mp4 は `out/scenes/`。章をつないだ mp4 は `/opt/venv/bin/python tools/build.py <physics|chem>`（親が用意する。無ければ後で）。
- 報告に必ず書く：作ったシーン一覧と各長さ、QA 結果、資料の問題ごとの対応（`docs/COVERAGE_<domain>.md`）、まだ弱い所、資料と食い違う所。
- **質問しない**。判断に迷ったら前提を `docs/ASSUMPTIONS_<domain>.md` に書いて進む。
