from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib.chem_apparatus import *
from lib import theme as th
from lib.text import T, M

RED, BLUE, YEL, GRN = "#E0605F", "#5C7FE8", "#F2D64B", "#6FBF73"


def cc(a, b, la, lb, **kw):
    return lambda s: color_change(a, b, la, lb, **kw).move_to([3.6, 0.3, 0])


def mg_fig(s):
    g, b, mg = mg_beaker([3.6, -0.2])
    s.bub = bubbles_at(3.6, -0.7)
    return VGroup(g, s.bub)


class C1P60A(ChemScene):
    """基本演習① 酸性・アルカリ性の水溶液（p.60）(1)〜(8)"""
    def construct(self):
        K = dict(kind="基本演習①", page="p.60")
        self.sub(tag="(1)", q=["青色リトマス紙を赤色に", "変える水溶液の性質は？"], sq="一問目。青色リトマス紙を赤色に変える性質は、何でしょう。",
                 fig=cc("#5C7FE8", "#E0605F", "青色リトマス紙", "赤色に", w=1.5), thk=4, think_prompt="考えてみましょう。",
                 steps=[("青色リトマス紙は…", "青色リトマス紙は、酸性のときに赤くなります。"), ("　酸性で 青 → 赤", None)],
                 ans="酸性", sa="答えは、酸性です。", **K)
        self.sub(tag="(2)", q=["酸性の水溶液にマグネシウム", "リボンを入れたとき", "発生する気体は？"], sq="二問目。酸性の水溶液にマグネシウムリボンを入れると、何の気体が発生するでしょう。",
                 fig=mg_fig, thk=4,
                 steps=[("m:Mg ＋ 酸 → <b>H<sub>2</sub></b>", "酸の水素イオンがマグネシウムと反応して、水素になります。", lambda s, f: [bubble_anim(s.bub, run_time=2.0)])],
                 ans="水素", sa="答えは、水素です。", **K)
        self.sub(tag="(3)", q=["緑色のBTB溶液を青色に", "変える水溶液の性質は？"], sq="三問目。緑色のBTB溶液を青色に変える性質は、何でしょう。",
                 fig=cc(GRN, "#4C7BEA", "緑色のBTB", "青色に", w=1.5), thk=4,
                 steps=[("BTB: 黄 ＝ 酸性", "BTB溶液は、酸性で黄色、アルカリ性で青色です。"), ("　　　青 ＝ アルカリ性", None)],
                 ans="アルカリ性", sa="答えは、アルカリ性です。", **K)
        self.sub(tag="(4)", q=["水酸化ナトリウム水溶液に", "無色のフェノールフタレイン", "溶液を加えると何色？"], sq="四問目。水酸化ナトリウム水溶液に、無色のフェノールフタレイン溶液を加えると、何色に変わるでしょう。",
                 fig=cc("#EAF4FF", "#E0605F", "無色", "赤色に", w=1.5), thk=4,
                 steps=[("水酸化ナトリウム水溶液は", "水酸化ナトリウム水溶液は、アルカリ性です。"), ("アルカリ性 → 赤色", "フェノールフタレイン溶液は、アルカリ性で赤くなります。")],
                 ans="赤色", sa="答えは、赤色です。", **K)
        self.sub(tag="(5)", q=["炭酸水・石灰水・食塩水の", "うち、中性はどれ？"], sq="五問目。炭酸水、石灰水、食塩水のうち、中性なのはどれでしょう。", thk=4,
                 steps=[("炭酸水　 → 酸性", "炭酸水は酸性、石灰水はアルカリ性です。"), ("石灰水　 → アルカリ性", None), ("食塩水　 → 中性", "食塩水は、どちらでもない中性です。")],
                 ans="食塩水", sa="答えは、食塩水です。", wide=True, **K)
        self.q6()
        self.sub(tag="(7)", q=["緑色のpH試験紙：", "m:酸性なら（　　）っぽい色", "アルカリ性なら（　　）っぽい色"], sq="七問目。pH試験紙は、酸性で何色っぽく、アルカリ性で何色っぽくなるでしょう。",
                 fig=lambda s: VGroup(color_change("#9BC97B", "#E0605F", "緑のpH試験紙", "赤っぽい色", w=1.3).move_to([3.5, 1.2, 0]),
                                      color_change("#9BC97B", "#5C7FE8", "緑のpH試験紙", "青っぽい色", w=1.3).move_to([3.5, -0.9, 0])), thk=4,
                 steps=[("酸性 → 赤っぽい色", "酸性なら赤っぽく、"), ("アルカリ性 → 青っぽい色", "アルカリ性なら青っぽくなります。")],
                 ans="酸性＝赤　アルカリ性＝青", sa="答えは、酸性が赤、アルカリ性が青です。", wide=True, **K)
        self.sub(tag="(8)", q=["pHの値：", "7は（　　）性", "7より小さいと（　　）性", "7より大きいと（　　）性"], sq="八問目。pHの値について、あてはまる言葉を入れましょう。", thk=5,
                 steps=[("pH 7 → 中性", "pH七は中性です。"), ("7より小さい → 酸性", "それより小さいと酸性、"), ("7より大きい → アルカリ性", "大きいとアルカリ性です。")],
                 ans="中性・酸性・アルカリ性", sa="答えは、中性、酸性、アルカリ性です。", wide=True, **K)

    def q6(self):
        K = dict(kind="基本演習①", page="p.60")
        rows = [["指示薬", "酸性", "中性", "アルカリ性"],
                ["青リトマス紙", "A", "×", "B"], ["赤リトマス紙", "C", "×", "D"],
                ["BTB溶液", "E", "緑", "F"], ["フェノールフタレイン", "G", "無色(×)", "H"]]
        ans = {"A": "赤", "B": "×", "C": "×", "D": "青", "E": "黄", "F": "青", "G": "×", "H": "赤"}
        colmap = {"赤": "#FF7B7B", "青": "#7FA2FF", "黄": "#F2D64B", "×": th.MUTED}

        def fig(s):
            s.tb6 = grid_table(rows, [3.0, 0.9, 1.5, 1.7], 0.62, px=th.SIZE_NOTE).move_to([3.4, 0.2, 0])
            return s.tb6

        def fill(keys):
            def fn(s, f):
                out = []
                for i in range(1, 5):
                    for j in range(1, 4):
                        k = rows[i][j]
                        if k in keys:
                            old = s.tb6.cells[i][j]
                            new = T(ans[k], th.SIZE_NOTE, colmap[ans[k]]).move_to(old)
                            out.append(Transform(old, new))
                return out
            return fn
        self.sub(tag="(6)", q=["表の空欄A〜Hに", "指示薬の色を入れる。", "変化しないときは×"], sq="六問目。表のA から H に、指示薬の色を入れましょう。変化しないときは、バツです。", fig=fig, thk=8, kind=K["kind"], page=K["page"],
                 steps=[("", "青リトマス紙は、酸性で赤、アルカリ性は変化なし。", fill({"A", "B"})),
                        ("", "赤リトマス紙は、アルカリ性で青、酸性は変化なし。", fill({"C", "D"})),
                        ("", "BTB溶液は、酸性で黄色、アルカリ性で青色です。", fill({"E", "F"})),
                        ("", "フェノールフタレインは、アルカリ性のときだけ赤です。", fill({"G", "H"}))],
                 ans="A赤 B× C× D青\nE黄 F青 G× H赤", sa="答えは、A赤、B×、C×、D青、E黄、F青、G×、H赤です。")


class C1P60B(ChemScene):
    """基本演習② 酸・アルカリとイオン（p.60）(1)〜(7)"""
    def construct(self):
        K = dict(kind="基本演習②", page="p.60")
        self.sub(tag="(1)", q=["酸性・アルカリ性の水溶液は", "すべて電解質か、非電解質か？"], sq="一問目。酸性やアルカリ性の水溶液は、電解質でしょうか、非電解質でしょうか。", thk=4, think_prompt="考えてみましょう。",
                 steps=[("電解質＝水に溶けて電離し、", "水に溶けて電離し、電流が流れる物質を、電解質といいます。"), ("　電流が流れる物質", None),
                        ("酸もアルカリも電離する", "酸もアルカリも、水の中で電離します。")],
                 ans="電解質", sa="答えは、電解質です。", wide=True, **K)
        self.sub(tag="(2)", q=["酸は、水溶液中で電離して", "何というイオンを生じるか？"], sq="二問目。酸は、水溶液中で電離して、何というイオンを生じるでしょう。", thk=4,
                 steps=[("m:HCl → <b>H<sup>+</sup></b> ＋ Cl<sup>−</sup>", "たとえば塩酸は、水素イオンと塩化物イオンに分かれます。")],
                 ans="水素イオン", sa="答えは、水素イオンです。", wide=True, **K)
        self.sub(tag="(3)", q=["塩酸に電圧を加えたとき、", "水素イオンは陽極と陰極の", "どちらに引き寄せられるか？"], sq="三問目。塩酸に電圧を加えると、水素イオンは、陽極と陰極のどちらに引かれるでしょう。", thk=5,
                 steps=[("m:H<sup>+</sup> は ＋の電気をもつ", "水素イオンは、プラスの電気を持つ陽イオンです。"), ("＋は −の極（陰極）へ", "陽イオンは、マイナスの極、つまり陰極に引かれます。")],
                 ans="陰極", sa="答えは、陰極です。", wide=True, **K)
        self.sub(tag="(4)", q=["アルカリは、水溶液中で電離して", "何というイオンを生じるか？"], sq="四問目。アルカリは、水溶液中で電離して、何というイオンを生じるでしょう。", thk=4,
                 steps=[("m:NaOH → Na<sup>+</sup> ＋ <b>OH<sup>−</sup></b>", "たとえば水酸化ナトリウムは、ナトリウムイオンと水酸化物イオンに分かれます。")],
                 ans="水酸化物イオン", sa="答えは、水酸化物イオンです。", wide=True, **K)
        self.sub(tag="(5)", q=["水酸化ナトリウム水溶液に電圧を", "加えたとき、水酸化物イオンは", "陽極と陰極のどちらへ？"], sq="五問目。水酸化ナトリウム水溶液に電圧を加えると、水酸化物イオンは、どちらの極へ引かれるでしょう。", thk=5,
                 steps=[("m:OH<sup>−</sup> は −の電気をもつ", "水酸化物イオンは、マイナスの電気を持つ陰イオンです。"), ("−は ＋の極（陽極）へ", "陰イオンは、プラスの極、つまり陽極に引かれます。")],
                 ans="陽極", sa="答えは、陽極です。", wide=True, **K)

        def fig6(s):
            s.rig = Rig(center=(3.6, -0.1), width=6.1, height=2.2, pole_left="cathode", label_inset=0.9,
                        strips=[dict(name="L", side="L", row_y=0.0, color="#9BC97B", length=2.2, h=0.7),
                                dict(name="R", side="R", row_y=0.0, color="#9BC97B", length=2.2, h=0.7)])
            s.ov = s.rig.overlay("L", "#E0605F")
            s.hs = swarm("H+", 3, s.rig, 0.0, s.rig.x_cathode(), scale=0.7)
            return VGroup(s.rig.group)

        def go(s, f):
            s.add(s.hs)
            return []

        def move(s, f):
            return [move_anim(s.hs, s.rig.x_cathode(), s.rig.cx, run_time=3.0), s.rig.spread_anim("L", 0.85, 3.0)]
        self.sub(tag="(6)", q=["塩酸をしみこませたろ紙の", "両側に pH試験紙。電圧を", "加えると変色した部分は", "陽極側・陰極側のどちら？"], sq="六問目。図で、pH試験紙の変色した部分は、陽極側と陰極側のどちらに広がるでしょう。",
                 fig=fig6, thk=6, steps=[("", "塩酸の水素イオンが、陰極へ動きます。", go), ("", "水素イオンが届いた所が、酸性の色、赤になります。", move)],
                 ans="陰極側", sa="答えは、陰極側です。", **K)
        self.sub(tag="(7)", q=["酸性・アルカリ性の水溶液が、", "それぞれ共通の性質を示す", "原因となっているイオンは？"], sq="七問目。酸性、アルカリ性の水溶液が、それぞれ共通の性質を示す原因のイオンは、何でしょう。", thk=5,
                 steps=[("m:酸性　　 ← <b>H<sup>+</sup></b>（水素イオン）", "酸性の性質のもとは、水素イオンです。"), ("m:アルカリ性 ← <b>OH<sup>−</sup></b>（水酸化物イオン）", "アルカリ性の性質のもとは、水酸化物イオンです。")],
                 ans="m:酸性：H<sup>+</sup>　アルカリ性：OH<sup>−</sup>", sa="答えは、酸性が水素イオン、アルカリ性が水酸化物イオンです。", wide=True, **K)


class C1P60Aa(C1P60A):
    """C1P60A 前半（長いので分割）。"""
    SUB_RANGE = (0, 4)


class C1P60Ab(C1P60A):
    """C1P60A 後半。"""
    SUB_RANGE = (4, 99)


class C1P60Ba(C1P60B):
    """C1P60B 前半（長いので分割）。"""
    SUB_RANGE = (0, 4)


class C1P60Bb(C1P60B):
    """C1P60B 後半。"""
    SUB_RANGE = (4, 99)
