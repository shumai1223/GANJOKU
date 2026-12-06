"""物理シーンの共通部品: 数値の表示、読み上げ用の読み仮名変換、問題の流れ（ask→think→line→ans）。

使い方:
    class X(PhysScene):
        def construct(self):
            self.ask("練習問題 1(2)", "p.143", "木片が一定の速さで動いているとき、…", narr="…")
            self.think(7, "では、考えてみましょう。")
            self.line(Tex(...), "式を立てます。")
            self.ans("答え　3 N", "答えは3ニュートンです。")
            self.next_q()
"""
import re
from fractions import Fraction
import sympy as sp
from manim import (VGroup, RoundedRectangle, FadeIn, FadeOut, RIGHT, LEFT, UP, DOWN, Rectangle, Create)
from . import theme as th
from .base import SciScene
from .problem import ProblemKit, Column
from .text import T, M, Tex

def XT(tex, px=th.SIZE_BODY, color=th.TEXT, **kw):
    """物理用の式。lib.text.Tex より 28% 大きく描き、周りの T() の本文と見た目の大きさをそろえる"""
    from manim import MathTex
    m = MathTex(tex, font_size=th.fs(px) * 1.35 * 1.28, color=color, **kw)
    m.qa_px = px
    return m


# ------------------------------------------------------------------ 数値の表示
def num(x, nd=3) -> str:
    """Fraction/int/float/sympy を表示用の文字列にする（有限小数は小数、そうでなければ a/b、√ は √）"""
    if isinstance(x, sp.Basic):
        if x.is_Integer:
            return str(int(x))
        if x.is_Rational:
            x = Fraction(int(x.p), int(x.q))
        else:
            s = str(sp.simplify(x)).replace("**", "^")
            s = s.replace("sqrt(", "√(")
            s = re.sub(r"√\((\d+)\)", r"√\1", s).replace("*", "")
            return s
    if isinstance(x, int):
        return str(x)
    if isinstance(x, float):
        x = Fraction(str(round(x, nd)))
    if isinstance(x, Fraction):
        if x.denominator == 1:
            return str(x.numerator)
        d = x.denominator
        while d % 2 == 0:
            d //= 2
        while d % 5 == 0:
            d //= 5
        if d == 1:
            s = f"{float(x):.{nd}f}".rstrip("0").rstrip(".")
            return s
        return f"{x.numerator}/{x.denominator}"
    return str(x)


def numtex(x, nd=3) -> str:
    """LaTeX 用。分数は \\frac、√ は \\sqrt"""
    if isinstance(x, sp.Basic) and not x.is_Rational:
        return sp.latex(sp.simplify(x))
    if isinstance(x, sp.Basic):
        x = Fraction(int(x.p), int(x.q))
    s = num(x, nd)
    m = re.fullmatch(r"(-?\d+)/(\d+)", s)
    if m:
        return rf"\frac{{{m.group(1)}}}{{{m.group(2)}}}"
    return s


def nu(x, unit="") -> str:
    """数値+単位の LaTeX: nu(3,'N') → '3\\,\\mathrm{N}'"""
    u = rf"\,\mathrm{{{unit}}}" if unit else ""
    return numtex(x) + u


# ------------------------------------------------------------------ 読み上げ用の変換
_UNITS = [("m/s²", "メートル毎秒毎秒"), ("cm/s", "センチメートル毎秒"), ("m/s", "メートル毎秒"), ("kg", "キログラム"),
          ("cm", "センチメートル"), ("N", "ニュートン"), ("J", "ジュール"), ("W", "ワット"), ("s", "秒"),
          ("g", "グラム"), ("m", "メートル")]
_UNIT_RE = re.compile(r"(?<![A-Za-z0-9.])(\d+(?:\.\d+)?)\s?(" + "|".join(re.escape(u) for u, _ in _UNITS) + r")(?![A-Za-z])")
_UD = dict(_UNITS)


def rd(text: str) -> str:
    """字幕の文を、読み上げ用の読み仮名まじりの文にする（数字+単位、× ÷ = √ ° など）"""
    t = text
    t = re.sub(r"(?<![\d/])(\d+)\s*/\s*(\d+)(?![\d/])", lambda m: f"{m.group(2)}分の{m.group(1)}", t)
    t = _UNIT_RE.sub(lambda m: m.group(1) + _UD[m.group(2)], t)
    for a, b in (("m/s²", "メートル毎秒毎秒"), ("cm/s", "センチメートル毎秒"), ("m/s", "メートル毎秒"),
                 ("×", "かける"), ("÷", "わる"), ("＝", "イコール"), ("=", "イコール"), ("＋", "たす"), ("+", "たす"),
                 ("√", "ルート"), ("°", "度"), ("μ", "ミュー"), ("−", "マイナス"), ("²", "の2乗"), ("・", "、"),
                 ("[J]", "ジュール"), ("[N]", "ニュートン"), ("[W]", "ワット"), ("[m]", "メートル"), ("[s]", "秒"), ("[m/s]", "メートル毎秒")):
        t = t.replace(a, b)
    return t


def _fits(sent):
    from .base import _wrap_sub
    try:
        _wrap_sub(sent)
        return True
    except ValueError:
        return False


def split_say(text: str, limit: int = 46):
    """長い語りを、字幕（1行24字・最大2行）に収まる文に分ける（句点→読点の順）"""
    out = []
    for sent in re.findall(r"[^。]+。?", text):
        sent = sent.strip()
        if not sent:
            continue
        if len(sent) <= limit and _fits(sent):
            out.append(sent)
            continue
        lim = limit
        while True:
            lim -= 4
            chunks, cur = [], ""
            for part in re.findall(r"[^、]+、?", sent):
                if len(cur) + len(part) <= lim:
                    cur += part
                else:
                    if cur:
                        chunks.append(cur)
                    cur = part
            if cur:
                chunks.append(cur)
            if all(_fits(c) for c in chunks) or lim < 12:
                break
        out.extend(chunks)
    return out


def wrap(text: str, n: float = 18.5):
    """幅 n 全角相当で折り返す（半角は 0.55）。句読点・括弧の直後を優先して折る。"""
    def w(c):
        return 1.0 if ord(c) > 0x2E80 or c in "×÷＝−・" else 0.55
    lines, cur, cw, lastbreak = [], "", 0.0, -1
    for c in text:
        cur += c
        cw += w(c)
        if c in "、。，）」 ":
            lastbreak = len(cur)
        if cw > n:
            if lastbreak > 0 and lastbreak >= len(cur) - 8:
                lines.append(cur[:lastbreak].rstrip())
                cur = cur[lastbreak:]
            else:
                lines.append(cur[:-1])
                cur = cur[-1]
            cw = sum(w(x) for x in cur)
            lastbreak = -1
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ シーン基底
class PhysScene(SciScene, ProblemKit):
    """物理の問題解説用。左カラムに文・式、右カラムに図。"""

    FIG_CENTER = (3.1, 0.25, 0)
    FIG_W, FIG_H = 5.5, 5.0

    def setup(self):
        super().setup()
        self.col = None
        self.chip = None
        self.fig = None
        self.misc = VGroup()

    def think(self, sec: float = 7.0, prompt: str | None = None, label: str = "考えよう", pos=(6.15, -1.65)):
        """考える間（円形タイマーは右下の隅。図と重ならない）"""
        super().think(sec, label=label, pos=pos, prompt=prompt)

    # ---- 語り: 文ごとに say→(最初だけアニメ)→sync
    def n(self, text: str, *anims, run_time=None, reading=None, pad=0.25, **kw):
        parts = split_say(text)
        for i, p in enumerate(parts):
            d = self.say(p, reading if (reading and len(parts) == 1) else rd(p))
            if i == 0 and anims:
                self.play(*anims, run_time=run_time if run_time else min(max(d, 0.6), 1.4), **kw)
            self.sync(pad)

    def n_with(self, text: str, anims_by_part: list, pad=0.25):
        """語りの文ごとに別のアニメを割り当てる。anims_by_part[i] は i 番目の文と同時に再生するアニメのリスト"""
        parts = split_say(text)
        for i, p in enumerate(parts):
            d = self.say(p, rd(p))
            an = anims_by_part[i] if i < len(anims_by_part) else []
            if an:
                self.play(*an, run_time=min(max(d, 0.6), 2.0))
            self.sync(pad)

    # ---- 問題
    def ask(self, kind: str, page: str, statement, narr: str | None = None, fig=None, px=th.SIZE_BODY, fig_anim=None, place=True):
        """問題提示: チップ＋問題文（左カラム）＋図（右カラム）。narr があれば読み上げる"""
        self.next_q(fade=self.col is not None, keep_chip=False)
        label = T(f"{kind}" + (f"（{page}）" if page else ""), th.SIZE_NOTE, th.BG, weight="BOLD")
        box = RoundedRectangle(corner_radius=0.12, width=label.width + 0.5, height=label.height + 0.3,
                               stroke_width=0, fill_color=th.HINT, fill_opacity=1)
        label.move_to(box)
        chip = VGroup(box, label)
        chip.to_corner(UP + LEFT, buff=0.35)
        label.qa_allow = True  # 色チップの上の文字
        self.chip = chip
        self.col = Column(self)
        lines_ = statement if isinstance(statement, (list, tuple)) else wrap(statement)
        grp = VGroup(*[T(s, px) for s in lines_]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        self.col.place(grp)
        anims = [FadeIn(chip, shift=DOWN * 0.2), FadeIn(grp, shift=RIGHT * 0.2)]
        if fig is not None:
            if place:
                self.place_fig(fig)
            else:
                self.fig = fig
            anims.append(fig_anim if fig_anim is not None else FadeIn(fig))
        if narr:
            self.n(narr, *anims, run_time=1.0)
        else:
            self.play(*anims, run_time=1.0)
        return grp

    def solve(self, kind, page, stmt, narr, steps, answer, ans_say, think=(7, "考えてみましょう。"), fig=None, place=False, px=th.SIZE_BODY, fig_anim=None):
        """問題1問分: 問題提示 → 考える間 → 手順（(文字列, 語り[, 種類])）→ 答えの箱。種類: ''通常 / 'ok'緑 / 'hint'水色 / 'tex' 式 / 'texok' 緑の式 / 'clear' 左カラムを消す"""
        self.ask(kind, page, stmt, narr=narr, fig=fig, place=place, px=px, fig_anim=fig_anim)
        if think:
            self.think(think[0], prompt=think[1])
        for st in steps:
            txt, say = st[0], st[1]
            sty = st[2] if len(st) > 2 else ""
            if sty == "clear":
                self.clear_col()
                continue
            if sty in ("tex", "texok"):
                m = XT(txt, th.SIZE_BODY, th.OK if sty == "texok" else th.TEXT)
            else:
                m = T(txt, th.SIZE_BODY, {"ok": th.OK, "hint": th.HINT, "warn": th.WARN}.get(sty, th.TEXT))
            if self.col.y - m.height < self.col.bottom + 0.05:
                self.clear_col()
            self.line(m, say)
        if self.col.y - 0.9 < self.col.bottom + 0.05:
            self.clear_col()
        self.ans(answer, ans_say)

    def place_fig(self, fig, w=None, h=None, center=None):
        """図を右カラムの枠に収める（はみ出すなら縮小。拡大はしない）"""
        w, h = w or self.FIG_W, h or self.FIG_H
        if fig.width > w:
            fig.scale(w / fig.width)
        if fig.height > h:
            fig.scale(h / fig.height)
        fig.move_to(center or self.FIG_CENTER)
        self.fig = fig
        return fig

    def line(self, mob, say: str | None = None, indent=0.0, reading=None, anim=None, runtime=None):
        """左カラムに1行積み、語りと同時に出す"""
        a = self.col.push(mob, indent=indent, anim=anim)
        if say:
            self.n(say, a, reading=reading, run_time=runtime)
        else:
            self.play(a, run_time=0.7)
        return mob

    def text(self, s, say=None, px=th.SIZE_BODY, color=th.TEXT, indent=0.0, reading=None):
        return self.line(T(s, px, color), say, indent, reading)

    def ans(self, s, say=None, color=th.OK, tex=False, reading=None):
        """答えの箱（緑）。左カラムに積む"""
        t = XT(s, th.SIZE_BODY, color) if tex else T(s, th.SIZE_BODY, color, weight="BOLD")
        box = RoundedRectangle(corner_radius=0.15, width=t.width + 0.6, height=t.height + 0.35,
                               stroke_color=color, stroke_width=4, fill_color=th.BG, fill_opacity=0.9)
        t.move_to(box)
        g = VGroup(box, t)
        self.col.place(g)
        if say:
            self.n(say, FadeIn(g, scale=0.92), reading=reading, run_time=0.7)
        else:
            self.play(FadeIn(g, scale=0.92), run_time=0.7)
        return g

    def next_q(self, fade=True, keep_chip=False, keep_fig=False):
        """前の問題の左カラム・チップ・図を消す"""
        outs = []
        if self.col is not None:
            outs.append(self.col.items)
        if self.chip is not None and not keep_chip:
            outs.append(self.chip)
        if self.fig is not None and not keep_fig:
            outs.append(self.fig)
        if self.misc is not None and len(self.misc.submobjects):
            outs.append(self.misc)
        if outs and fade:
            self.play(*[FadeOut(o) for o in outs], run_time=0.5)
        elif outs:
            self.remove(*outs)
        self.col, self.chip, self.misc = None, None, VGroup()
        if not keep_fig:
            self.fig = None

    def clear_col(self):
        """左カラムだけを消して先頭から積み直す（問題文は消える）"""
        if self.col is not None and len(self.col.items):
            self.play(self.col.clear(), run_time=0.4)

    def new_col(self):
        self.col = Column(self)
        return self.col

    # ---- よく使う場面
    def chapter_card(self, kicker, title, goal=None, hold=0.5, narration=None):
        parts = split_say(narration) if narration else []
        first = parts[0] if parts else None
        super().chapter_card(kicker, title, goal, hold, narration=first)
        for p in parts[1:]:
            self.n(p)

    def heading(self, s, color=th.TEXT):
        from .text import Title
        t = Title(s, color)
        self.play(FadeIn(t, shift=DOWN * 0.2), run_time=0.5)
        return t

    def rule_box(self, lines_, color=th.HINT, y=None, px=th.SIZE_BODY, width=None):
        """「ルールを1行」の枠。lines_ は文字列のリスト（または Mobject のリスト）"""
        items = [T(s, px, th.TEXT) if isinstance(s, str) else s for s in lines_]
        g = VGroup(*items).arrange(DOWN, buff=0.18)
        box = RoundedRectangle(corner_radius=0.18, width=max(g.width + 0.8, width or 0), height=g.height + 0.5,
                               stroke_color=color, stroke_width=5, fill_color=th.PANEL, fill_opacity=0.9)
        g.move_to(box)
        out = VGroup(box, g)
        if y is not None:
            out.move_to([0, y, 0])
        return out


class MistakeMixin:
    """「よくある間違い」の1画面: 問い → ×（赤）→ ○（緑）"""

    def mistake(self, title, question, wrong, right, why, say_q, say_w, say_r, fig=None):
        self.next_q(fade=self.col is not None)
        t = T(title, th.SIZE_BODY, th.WARN, weight="BOLD")
        self.chip = t
        t.to_corner(UP + LEFT, buff=0.35)
        self.col = Column(self)
        q = VGroup(*[T(s, th.SIZE_BODY) for s in (question if isinstance(question, list) else wrap(question))]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        self.col.place(q)
        an = [FadeIn(t), FadeIn(q)]
        if fig is not None:
            self.place_fig(fig)
            an.append(FadeIn(fig))
        self.n(say_q, *an, run_time=0.9)
        wl = VGroup(T("×", th.SIZE_TITLE, th.NG, weight="BOLD"), *[T(s, th.SIZE_BODY, th.NG) for s in wrong]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        self.line(wl, say_w)
        rl = VGroup(T("○", th.SIZE_TITLE, th.OK, weight="BOLD"), *[T(s, th.SIZE_BODY, th.OK) for s in right]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        self.line(rl, say_r)
        if why:
            self.line(T(why[0], th.SIZE_BODY, th.MUTED), why[1])
