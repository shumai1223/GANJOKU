"""第6章（PDF 問98〜106）で使う図の部品。"""
from manim import *
from lib.chem_parts import *
from lib import theme as th
from lib.text import T, M

YEL, GRN, BLU = "#F2D64B", "#6FBF73", "#4C7BEA"
ACID_C, ALK_C, NEUT_C = "#FF8A8A", "#8FB5FF", "#C9D3E6"


def pick_list(items, cols=2, x=3.6, ytop=2.3, colw=3.3, rowh=0.62, px=th.SIZE_BODY):
    """記号つきの選択肢の一覧。items=[(記号, 名前（'<'を含めば M）), ...]。g.rows[記号] が各行。"""
    g = VGroup()
    g.rows = {}
    n = len(items)
    per = (n + cols - 1) // cols
    for i, (k, nm) in enumerate(items):
        c, r = divmod(i, per)
        row = VGroup(T(k, px, th.WARN, weight="BOLD"), cell(nm, px, th.TEXT)).arrange(RIGHT, buff=0.15)
        row.move_to([x - (cols - 1) * colw / 2 + c * colw, ytop - r * rowh, 0])
        row.align_to([x - (cols - 1) * colw / 2 + c * colw - colw / 2 + 0.1, 0, 0], LEFT)
        g.add(row)
        g.rows[k] = row
    return g


def recolor(g, keys, color):
    return [g.rows[k].animate.set_color(color) for k in keys]


def ph_bar(x=3.6, y=0.6, w=6.0):
    cols = ["#FF6B6B", "#FF8A5C", "#FFB04D", "#F2D64B", "#C9DE5A", "#8FD36E", "#5EE29A", "#5EE29A", "#4FD1C5", "#4FA8E8",
            "#4C7BEA", "#6A63E0", "#7E55D6", "#8E4DCB"]
    cw = w / 14
    bar = VGroup(*[Rectangle(width=cw, height=0.6, stroke_width=0, fill_color=c, fill_opacity=0.95) for c in cols]).arrange(RIGHT, buff=0).move_to([x, y, 0])
    t0 = T("0", th.SIZE_NOTE).next_to(bar, DOWN, buff=0.15).align_to(bar, LEFT)
    t14 = T("14", th.SIZE_NOTE).next_to(bar, DOWN, buff=0.15).align_to(bar, RIGHT)
    t7 = T("7", th.SIZE_BODY, th.OK, weight="BOLD").next_to(bar, DOWN, buff=0.15).set_x(bar.get_center()[0])
    la = T("酸性", th.SIZE_NOTE, th.NG).next_to(bar, UP, buff=0.2).align_to(bar, LEFT)
    lb = T("アルカリ性", th.SIZE_NOTE, th.HINT).next_to(bar, UP, buff=0.2).align_to(bar, RIGHT)
    lc = T("中性", th.SIZE_NOTE, th.OK).next_to(bar, UP, buff=0.2).set_x(bar.get_center()[0])
    return VGroup(bar, t0, t14, t7, la, lb, lc)


def chips(rows, x=3.6, y0=1.4, dy=1.5, w=2.0):
    """[(色, 文字, 説明), ...] を縦に並べる。"""
    g = VGroup()
    for i, (col, lab, desc) in enumerate(rows):
        c = RoundedRectangle(corner_radius=0.1, width=w, height=1.0, stroke_color="#DDE3F0", stroke_width=2, fill_color=col, fill_opacity=0.95)
        t = T(desc, th.SIZE_BODY, th.TEXT)
        l = T(lab, th.SIZE_BODY, th.BG, weight="BOLD").move_to(c)
        r = VGroup(VGroup(c, l), t).arrange(RIGHT, buff=0.25)
        r.move_to([x, y0 - i * dy, 0])
        g.add(r)
    return g
