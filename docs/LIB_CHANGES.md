# 共通ライブラリへの変更（物理担当）

共通ファイル（lib/base.py, theme.py, text.py, problem.py, qa.py, tts.py, audit.py）の **動作は変えていない**。変更・追加は以下のみ。

## tools/render.py（ハッシュの対象のみ変更）
- `src_hash` で、物理シーン以外のシーンのキャッシュハッシュに `lib/phys_*.py` と `model/physics*.py` を含めない（物理側の編集で化学・天体のレンダリングキャッシュが無効にならないように）。物理シーンのハッシュは従来どおり lib/・model/ 全体を含む。レンダリング結果は変えない。

## 物理専用ファイル（新規）
- `lib/phys_common.py`（PhysScene, MistakeMixin, num/numtex/nu, rd, split_say, wrap, solve など）
- `lib/phys_fig.py`（force_arrow, scale_key, Graph, EnergyBars）
- `lib/phys_pulley.py`（Rig: fixed/movable/same/separate、force_arrows、count_marks）
- `lib/phys_mech.py`（Incline, Lever, WheelAxle, 床・階段・押す図・摩擦の図）
- `lib/phys_energy.py`（PathSim: 摩擦なしの経路運動の数値積分、drive）
- `model/physics.py`（全問の答えと幾何）

## 共有ファイルへの追記
- なし（lib/text.py, lib/theme.py などは未変更）。

# 共通ライブラリへの変更（天体2D後半担当）

共通ファイル（lib/base.py, theme.py, text.py, problem.py, qa.py, tts.py, audit.py, gl3d.py, space.py）の **動作は変えていない**。model/astro.py は未変更（読み取りのみ）。

## 天体2D後半 専用ファイル（新規）
- `lib/astro2d_x2.py`（QuizMixin, Column, MoonOrbitView, VenusOrbitView, cone_fig, sun_disc, prominence_arc, corona_ring, solar_row, phase_disc/moon_disc/venus_disc, choice_row, SkyStrip, disc_intersection など）
- `model/astro_prob_x2.py`（全問の答えと幾何）
- `scenes/astro/probs_x2_*.py`（30 シーン）、`scenes/astro/reg_x2.py`（CH_X2）
- `tests/test_astro_x2.py`、`tools/gen_audit_astro_x2.py`、`tools/gen_docs_astro_x2.py`

## 天体2D前半(x1) 専用ファイル（新規。共有ファイルの挙動変更なし）
- `lib/astro2d_x1.py`（SeasonOrbit, EarthSection, HemiView, Chart, rise_set_chart, shadow_view, hemi_paths ほか図部品）、`lib/astro2d_flow_x1.py`（AstroScene：say の字幕自動分割・章の扉/まとめ）
- `model/astro_prob_x1.py`（全問の答えと幾何。model/astro.py は読み取りのみ）
- `scenes/astro/probs_x1_*.py`（27 シーン）、`scenes/astro/reg_x1.py`（CH_X1）
- `tests/test_astro_x1.py`、`docs/answers_audit_astro_x1.md`、`docs/COVERAGE_astro_x1.md`、`docs/PROGRESS_astro_x1.md`
