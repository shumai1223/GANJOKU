"""文字オブジェクトの生成。必ずここを通す（サイズ下限・フォント統一・QA用の印を付けるため）。"""
from manim import Text, MarkupText, MathTex, VGroup, DOWN, LEFT, RIGHT, UP, ORIGIN
from . import theme as th


def T(text: str, px: float = th.SIZE_BODY, color: str = th.TEXT, weight: str = "NORMAL", **kw) -> Text:
    """和文テキスト。px は CSS px 相当（本文44以上・見出し64以上・注記34以上）。"""
    if px < th.MIN_PX:
        raise ValueError(f"文字が小さすぎる: {px}px < {th.MIN_PX}px  ({text!r})")
    t = Text(text, font=th.FONT, font_size=th.fs(px), color=color, weight=weight, **kw)
    t.qa_px = px
    return t


def M(markup: str, px: float = th.SIZE_BODY, color: str = th.TEXT, **kw) -> MarkupText:
    """Pango マークアップ付きテキスト。H<sub>2</sub>O、Na<sup>+</sup>、<b>…</b>、<span color='#f00'>…</span> など。"""
    if px < th.MIN_PX:
        raise ValueError(f"文字が小さすぎる: {px}px < {th.MIN_PX}px  ({markup!r})")
    t = MarkupText(markup, font=th.FONT, font_size=th.fs(px), color=color, **kw)
    t.qa_px = px
    return t


def Title(text: str, color: str = th.TEXT) -> Text:
    t = T(text, th.SIZE_TITLE, color, weight="BOLD")
    t.move_to([0, th.TITLE_Y, 0])
    return t


def Tex(tex: str, px: float = th.SIZE_BODY, color: str = th.TEXT, **kw) -> MathTex:
    """数式。px は文字高さの目安（MathTex の font_size に換算）。"""
    m = MathTex(tex, font_size=th.fs(px) * 1.35, color=color, **kw)
    m.qa_px = px
    return m


def lines(texts, px: float = th.SIZE_BODY, color: str = th.TEXT, buff: float = 0.18, align=LEFT) -> VGroup:
    """複数行を縦に並べる（各行は別オブジェクト）。"""
    g = VGroup(*[T(s, px, color) for s in texts])
    g.arrange(DOWN, aligned_edge=align, buff=buff)
    return g
