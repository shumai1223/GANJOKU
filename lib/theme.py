"""見た目の定数（layout）。物理・天文の数値は置かない（それは model/ に集約）。

画面は 1920x1080。Manim のフレームは高さ 8 単位なので 1 単位 = 135 px。
Manim の Text の font_size と「CSS px」の対応は実測で決めた（tests/test_theme.py で再検証）:
    Text(font_size=48) の和文グリフの高さ = 0.6156 単位 = 83.1 px  →  グリフ高 ≈ 1.73 × font_size [px]
    和文グリフは em ボックスの約 0.92 倍の高さなので  CSS px ≈ 1.87 × font_size
よって fs(px) = px / 1.87 。
"""
from manim import (ManimColor, config)

FONT = "Noto Sans CJK JP"
FRAME_W, FRAME_H = 14.2222, 8.0          # Manim 単位
PX_PER_UNIT = 1080 / FRAME_H             # 135
PX_PER_FS = 1.87

SIZE_TITLE = 64   # 見出し(px)  >= 64
SIZE_BODY = 44    # 本文(px)    >= 44
SIZE_NOTE = 34    # 注記(px)    >= 34
MIN_PX = 34


def fs(px: float) -> float:
    """CSS px -> Manim font_size"""
    return px / PX_PER_FS


def px_of(font_size: float) -> float:
    return font_size * PX_PER_FS


# ---- 色（CONVENTIONS.md の色表と一致させること）-----------------------
BG = "#0E1424"
TEXT = "#F4F6FA"
MUTED = "#B4BED2"       # 注記用（BG とのコントラスト比 >= 4.5）
PANEL = "#1A2236"       # 図の背景パネル
LINE = "#8FA0BF"

SUN = "#FFD23F"         # 太陽＝黄
EARTH = "#3FA7FF"       # 地球＝青
MOON = "#D8DCE3"        # 月＝灰白
VENUS = "#FF9F43"       # 金星＝橙
AXIS = "#FF4D4D"        # 地軸＝赤
OK = "#5EE29A"          # 正解・答え
NG = "#FF6B6B"          # 間違い(×)
HINT = "#6EE7F9"        # 補助線・注目
WARN = "#FFB84D"
FORCE = "#FFD23F"       # 力の矢印（物理）
WEIGHT = "#FF6B6B"      # 重力
NORMAL_F = "#6EE7F9"    # 垂直抗力
PURPLE = "#B692FF"

# ---- 画面レイアウト（Manim 単位）---------------------------------------
SUB_Y0 = -2.55                  # 字幕帯の上端。これより下は字幕専用
CONTENT_TOP = 3.0               # 見出しの下
CONTENT_BOTTOM = -2.45          # 字幕帯の上
TITLE_Y = 3.5
LEFT_X0, LEFT_X1 = -6.9, -0.3   # 左カラム（文・式）
RIGHT_X0, RIGHT_X1 = 0.3, 6.9   # 右カラム（図）
SAFE_X = 7.0                    # これより外へ文字を出さない

SUB_MAX_CHARS_PER_LINE = 24
SUB_MAX_LINES = 2
SUB_MIN_SEC = 1.5
SUB_SEC_PER_CHAR = 0.15

DEFAULT_FPS = 30
