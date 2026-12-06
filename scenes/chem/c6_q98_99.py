from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib.chem_apparatus import *
from lib.chem_figs import *
from lib import theme as th
from lib.text import T, M
from scenes.chem.c6_common import *

SUBS = [("A", "NaOH水溶液"), ("B", "塩酸"), ("C", "硫酸"), ("D", "エタノール"), ("E", "Ba(OH)<sub>2</sub>水溶液"), ("F", "石灰水"), ("G", "酢酸"),
        ("H", "アンモニア水"), ("I", "食塩水"), ("J", "炭酸水"), ("K", "せっけん水"), ("L", "砂糖水"), ("M", "レモン汁")]
ACID, ALK = "BCGJM", "AEFHK"


class C6Q98(ChemScene):
    """PDF 問98 要点整理（酸性・アルカリ性の水溶液／指示薬／pH）。"""

    def construct(self):
        K = dict(kind="問98", page="PDF p.3")

        def lst(s):
            s.pl = pick_list(SUBS, cols=2, x=3.6, ytop=2.1, colw=3.3, rowh=0.7)
            return s.pl

        def paint(keys, col):
            return lambda s, f: recolor(s.pl, keys, col)
        self.sub(tag="①②", q=["A〜Mのうち、酸性の水溶液は", "（①）、アルカリ性は（②）。"], sq="問九十八、要点整理です。まず、AからMのうち、酸性の水溶液と、アルカリ性の水溶液を、すべて選びましょう。",
                 fig=lst, thk=9, think_prompt="一つずつ考えましょう。",
                 steps=[("酸性 → B, C, G, J, M", "酸性は、塩酸、硫酸、酢酸、炭酸水、レモン汁です。", paint(ACID, ACID_C)),
                        ("アルカリ性 → A, E, F, H, K", "アルカリ性は、水酸化ナトリウム、水酸化バリウム、石灰水、アンモニア水、せっけん水です。", paint(ALK, ALK_C)),
                        ("中性 → D, I, L", "エタノール、食塩水、砂糖水は、中性です。")],
                 ans="① B, C, G, J, M　② A, E, F, H, K", sa="答えは、一が B、C、G、J、M。二が A、E、F、H、K です。", wide=False, **K)

        def lit(s):
            a = color_change(BLUE_LITMUS, RED_AFTER, "青色リトマス紙", "赤色に").move_to([3.6, 1.2, 0])
            b = color_change(RED_LITMUS, BLUE_AFTER, "赤色リトマス紙", "青色に").move_to([3.6, -1.1, 0])
            return VGroup(a, b)
        self.sub(tag="③④", q=["リトマス紙：酸は（③）、", "アルカリは（④）に変化。", "（赤→青／青→赤）"], sq="次に、リトマス紙です。酸性とアルカリ性で、それぞれどう変わるでしょう。", fig=lit, thk=6,
                 steps=[("酸性：青色リトマス紙が 青 → 赤", "酸性では、青色のリトマス紙が、赤くなります。"), ("アルカリ性：赤色リトマス紙が 赤 → 青", "アルカリ性では、赤色のリトマス紙が、青くなります。")],
                 ans="③ 青→赤　④ 赤→青", sa="答えは、三が青から赤、四が赤から青です。", **K)
        self.sub(tag="⑤⑥⑦", q=["BTB溶液：酸は（⑤）色、", "アルカリは（⑥）色、", "中性は（⑦）色。"], sq="BTB溶液の色です。酸性、アルカリ性、中性の順に、答えましょう。",
                 fig=lambda s: chips([(YEL, "黄", "酸性"), (GRN, "緑", "中性"), (BLU, "青", "アルカリ性")]), thk=6,
                 steps=[("酸性 → 黄色", "酸性は、黄色です。"), ("アルカリ性 → 青色", "アルカリ性は、青色です。"), ("中性 → 緑色", "中性は、緑色です。")],
                 ans="⑤ 黄　⑥ 青　⑦ 緑", sa="答えは、五が黄、六が青、七が緑です。", **K)
        self.sub(tag="⑧⑨", q=["フェノールフタレイン溶液：", "（⑧）のとき（⑨）色に変化。", "（酸／アルカリ）"], sq="フェノールフタレイン溶液は、どんなときに、何色になるでしょう。",
                 fig=lambda s: color_change("#EEF2F8", "#E8528F", "無色", "赤色").move_to([3.6, 0.4, 0]), thk=5,
                 steps=[("アルカリ性のとき、無色 → 赤", "アルカリ性のときだけ、無色から赤色に変わります。")],
                 ans="⑧ アルカリ　⑨ 赤", sa="答えは、八がアルカリ、九が赤です。", **K)

        def mgfig(s):
            grp, b, mg = mg_beaker([3.6, -0.3], color=YEL, opacity=0.55, w=5.2, h=4.2)
            bu = bubbles_at(3.6, -0.3, 6)
            s.mgbu = bu
            return VGroup(grp, bu)
        self.sub(tag="⑩⑪", q=["マグネシウム：（⑩）のとき", "（⑪）（気体）が発生。", "（酸／アルカリ）"], sq="マグネシウムを入れたとき、どんな水溶液で、何の気体が発生するでしょう。", fig=mgfig, thk=6,
                 steps=[("酸性のとき、水素が発生", "酸性の水溶液に入れると、水素が発生します。", lambda s, f: [bubble_anim(s.mgbu, rise=1.4, run_time=2.4)])],
                 ans="⑩ 酸　⑪ 水素", sa="答えは、十が酸、十一が水素です。", **K)
        self.sub(tag="⑫⑬⑭", q=["pH：中性は（⑫）。", "酸のとき⑫より（⑬：大／小）、", "アルカリのとき⑫より（⑭：大／小）。"], sq="最後に、ピーエイチです。中性の値と、酸性、アルカリ性での大小を答えましょう。", fig=lambda s: ph_bar(), thk=7,
                 steps=[("中性：pH ＝ 7", "中性のピーエイチは、七です。"), ("酸性：7 より小さい", "酸性は、七より小さい値です。"), ("アルカリ性：7 より大きい", "アルカリ性は、七より大きい値です。")],
                 ans="⑫ 7　⑬ 小　⑭ 大", sa="答えは、十二が七、十三が小、十四が大です。", **K)


def rig99(s, exp):
    s.rig = litmus_rig(center=(3.6, -0.1), width=6.1, height=3.4, strip_len=2.2, inset=0.9, band="塩酸" if exp == 1 else "NaOH水溶液",
                       pole_left="anode", labels=["ア", "ウ", "イ", "エ"])
    s.ions, s.anims = litmus_run(s.rig, exp)
    return s.rig.group


def run99(s, f):
    for g in s.ions:
        s.add(s.extra(g))
    return s.anims


class C6Q99(ChemScene):
    """PDF 問99 要点整理（水素イオンと水酸化物イオン／イオンの移動の実験1・2）。"""

    def construct(self):
        K = dict(kind="問99", page="PDF p.4")
        self.sub(tag="①〜④", q=["酸：（①）イオン（イオン式は②）", "塩酸の電離式：（③）", "硫酸の電離式：（④）"], sq="問九十九です。酸の性質のもとになるイオンと、塩酸と硫酸の電離式を答えましょう。", thk=8,
                 steps=[("m:酸 ← 水素イオン H<sup>+</sup>", "酸の性質のもとは、水素イオンです。"), ("m:HCl → H<sup>+</sup> ＋ Cl<sup>−</sup>", "塩酸は、水素イオンと塩化物イオンに電離します。"),
                        ("m:H<sub>2</sub>SO<sub>4</sub> → 2H<sup>+</sup> ＋ SO<sub>4</sub><sup>2−</sup>", "硫酸は、水素イオンが二個と、硫酸イオンに電離します。")],
                 ans="m:①水素 ②H<sup>+</sup> ③HCl→H<sup>+</sup>+Cl<sup>−</sup>", sa="答えは、水素イオン、H⁺。塩酸と硫酸の式は、画面のとおりです。", wide=True, **K)
        self.sub(tag="⑤〜⑦", q=["アルカリ：（⑤）イオン（イオン式は⑥）", "水酸化ナトリウム水溶液の電離式：（⑦）"], sq="アルカリの性質のもとになるイオンと、水酸化ナトリウムの電離式を答えましょう。", thk=7,
                 steps=[("m:アルカリ ← 水酸化物イオン OH<sup>−</sup>", "アルカリの性質のもとは、水酸化物イオンです。"), ("m:NaOH → Na<sup>+</sup> ＋ OH<sup>−</sup>", "水酸化ナトリウムは、ナトリウムイオンと水酸化物イオンに電離します。")],
                 ans="m:⑤水酸化物 ⑥OH<sup>−</sup> ⑦NaOH→Na<sup>+</sup>+OH<sup>−</sup>", sa="答えは、水酸化物イオン、OH⁻。そして、NaOH → Na⁺ ＋ OH⁻ です。", wide=True, **K)
        q1 = ["実験1：塩酸をしみこませたろ紙", "（図：左が陽極、右が陰極）"]
        self.sub(tag="⑧〜⑪", q=q1 + ["（⑧）イオンが⑨（陽極／陰極）", "へ移動→⑩（ア〜エ）のリトマス紙が", "（⑪）色に変化。"], sq="実験一です。塩酸をしみこませたろ紙に電圧を加えます。図は、左が陽極、右が陰極です。どのイオンが、どちらへ動き、どのリトマス紙が、何色になるでしょう。",
                 fig=lambda s: rig99(s, 1), thk=9, think_prompt="極の位置に注意しましょう。",
                 steps=[("m:H<sup>+</sup>（＋）→ 陰極（−）＝右", "プラスの水素イオンは、マイナスの陰極へ。この図では、右です。", run99),
                        ("右の青リトマス紙 エ → 赤", "右にある青いリトマス紙、エが、赤くなります。", lambda s, f: [Indicate(s.rig.strips["D"], color=th.OK, scale_factor=1.0)])],
                 ans="⑧水素 ⑨陰極 ⑩エ ⑪赤", sa="答えは、水素イオンが陰極へ、エのリトマス紙が、赤になります。", **K)
        q2 = ["実験2：水酸化ナトリウム水溶液を", "しみこませたろ紙（左が陽極）"]
        self.sub(tag="⑫〜⑮", q=q2 + ["（⑫）イオンが⑬（陽極／陰極）", "へ移動→⑭（ア〜エ）のリトマス紙が", "（⑮）色に変化。"], sq="今度は、水酸化ナトリウム水溶液です。どのイオンが、どちらへ動き、どのリトマス紙が、何色になるでしょう。",
                 fig=lambda s: rig99(s, 2), thk=9,
                 steps=[("m:OH<sup>−</sup>（−）→ 陽極（＋）＝左", "マイナスの水酸化物イオンは、プラスの陽極へ。この図では、左です。", run99),
                        ("左の赤リトマス紙 ア → 青", "左にある赤いリトマス紙、アが、青くなります。", lambda s, f: [Indicate(s.rig.strips["A"], color=th.OK, scale_factor=1.0)])],
                 ans="⑫水酸化物 ⑬陽極 ⑭ア ⑮青", sa="答えは、水酸化物イオンが陽極へ、アのリトマス紙が、青になります。", **K)

        def tube(x):
            def f(s):
                s.rig, s.ions, s.anims = tube_rig(center=(3.5, 0.5), width=5.9, height=2.4, strip_len=2.2, inset=0.9, x=x, pre=0.12)
                return s.rig.group
            return f
        self.sub(tag="⑯⑰", q=["実験2：BTB入りの寒天に、", "Xのろ紙をはさむ。", "Xが塩酸のとき、まわりは", "（⑯青／黄）色に変化し、", "（⑰陰極／陽極）方向に広がる。"], sq="実験二です。BTB溶液入りの寒天に、Xをしみこませたろ紙をはさみます。Xが塩酸のとき、まわりは何色になり、どちらの方向へ広がるでしょう。",
                 fig=tube("HCl"), thk=8,
                 steps=[("塩酸 → 酸性 → BTBは黄色", "塩酸は酸性なので、BTB溶液は黄色になります。", lambda s, f: [s.rig.pre_anim]),
                        ("m:H<sup>+</sup> が陰極へ動く → 黄色が陰極方向へ", "黄色のもとの水素イオンが陰極へ動くので、黄色は陰極方向へ広がります。", run99)],
                 ans="⑯ 黄色　⑰ 陰極", sa="答えは、黄色で、陰極方向です。", **K)
        self.sub(tag="⑱⑲", q=["Xが水酸化ナトリウム水溶液の", "とき、まわりは（⑱青／黄）色に", "変化し、（⑲陰極／陽極）方向", "に広がる。"], sq="Xが水酸化ナトリウム水溶液のとき、まわりは何色になり、どちらの方向へ広がるでしょう。",
                 fig=tube("NaOH"), thk=8,
                 steps=[("NaOH → アルカリ性 → BTBは青色", "水酸化ナトリウムはアルカリ性なので、BTB溶液は青色になります。", lambda s, f: [s.rig.pre_anim]),
                        ("m:OH<sup>−</sup> が陽極へ動く → 青色が陽極方向へ", "青色のもとの水酸化物イオンが陽極へ動くので、青色は陽極方向へ広がります。", run99)],
                 ans="⑱ 青色　⑲ 陽極", sa="答えは、青色で、陽極方向です。", **K)


class C6Q99a(C6Q99):
    """C6Q99 前半（長いので分割）。"""
    SUB_RANGE = (0, 3)


class C6Q99b(C6Q99):
    """C6Q99 後半。"""
    SUB_RANGE = (3, 99)
