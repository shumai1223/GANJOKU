"""レイアウト検査。すべての文字・ラベルを画面(px)座標の外接箱にして、
(a) 画面外にはみ出していないか (b) 文字どうし重なっていないか (c) 図の線が文字を横切っていないか、を調べる。
3D のビルボードラベルは、投影後の 2D 文字として scene に載っているので同じ検査で拾える。

例外: オブジェクトに  obj.qa_skip = True  （検査対象から外す）、 obj.qa_allow = True （重なりを許可）を付ける。
"""
import numpy as np
from manim import Text, MarkupText, MathTex, Tex as _Tex, VMobject
from . import theme as th

TEXT_TYPES = (Text, MarkupText, MathTex, _Tex)
PXU = th.PX_PER_UNIT
OFF_MARGIN = 4.0     # px
OVERLAP_MIN_PX = 3.0


def _px_bbox(m):
    l, r = m.get_left()[0], m.get_right()[0]
    t, b = m.get_top()[1], m.get_bottom()[1]
    x0 = (l + th.FRAME_W / 2) * PXU
    x1 = (r + th.FRAME_W / 2) * PXU
    y0 = (th.FRAME_H / 2 - t) * PXU
    y1 = (th.FRAME_H / 2 - b) * PXU
    return x0, y0, x1, y1


def _walk(mobs, texts, shapes, skip=False):
    for m in mobs:
        sk = skip or getattr(m, "qa_skip", False)
        if isinstance(m, TEXT_TYPES):
            if not sk and len(m.submobjects) > 0 and m.get_fill_opacity() > 0.02:
                texts.append(m)
            continue
        if isinstance(m, VMobject) and m.has_points() and not sk:
            shapes.append(m)
        if m.submobjects:
            _walk(m.submobjects, texts, shapes, sk)


def _sample_shape(m, n=6):
    """曲線を各ベジェ区間 n 点でサンプルして (N,2) の画面px座標を返す。"""
    pts = m.points
    if len(pts) < 4:
        return np.zeros((0, 2))
    segs = pts[: (len(pts) // 4) * 4].reshape(-1, 4, 3)
    t = np.linspace(0, 1, n)[None, :, None]
    p = ((1 - t) ** 3 * segs[:, 0:1] + 3 * (1 - t) ** 2 * t * segs[:, 1:2]
         + 3 * (1 - t) * t ** 2 * segs[:, 2:3] + t ** 3 * segs[:, 3:4]).reshape(-1, 3)
    x = (p[:, 0] + th.FRAME_W / 2) * PXU
    y = (th.FRAME_H / 2 - p[:, 1]) * PXU
    return np.stack([x, y], 1)


def check(scene, label=""):
    """現在の画面の違反リストを返す。"""
    texts, shapes = [], []
    _walk(list(scene.mobjects), texts, shapes)
    boxes = [(t, _px_bbox(t)) for t in texts]
    out = []
    W, H = 1920, 1080
    for t, (x0, y0, x1, y1) in boxes:
        name = getattr(t, "text", None) or t.__class__.__name__
        if x0 < OFF_MARGIN or y0 < OFF_MARGIN or x1 > W - OFF_MARGIN or y1 > H - OFF_MARGIN:
            out.append({"kind": "offscreen", "text": str(name)[:30], "bbox": [round(v) for v in (x0, y0, x1, y1)]})
        px = getattr(t, "qa_px", None)
        if px is not None and px < th.MIN_PX:
            out.append({"kind": "too_small", "text": str(name)[:30], "px": px})
    # 文字どうし
    for i in range(len(boxes)):
        ti, (a0, b0, a1, b1) = boxes[i]
        for j in range(i + 1, len(boxes)):
            tj, (c0, d0, c1, d1) = boxes[j]
            if getattr(ti, "qa_allow", False) or getattr(tj, "qa_allow", False):
                continue
            ox = min(a1, c1) - max(a0, c0)
            oy = min(b1, d1) - max(b0, d0)
            if ox > OVERLAP_MIN_PX and oy > OVERLAP_MIN_PX:
                out.append({"kind": "text_text",
                            "a": str(getattr(ti, "text", "?"))[:24], "b": str(getattr(tj, "text", "?"))[:24],
                            "overlap_px": [round(ox), round(oy)]})
    # 線が文字を横切る
    samples = []
    for s in shapes:
        if getattr(s, "qa_allow", False):
            continue
        sw = s.get_stroke_width() if hasattr(s, "get_stroke_width") else 0
        fo = s.get_fill_opacity() if hasattr(s, "get_fill_opacity") else 0
        so = s.get_stroke_opacity() if hasattr(s, "get_stroke_opacity") else 0
        if sw <= 0 and fo <= 0:
            continue
        if so <= 0.05 and fo > 0.0 and sw <= 0:
            pass
        samples.append((s, _sample_shape(s)))
    for t, (x0, y0, x1, y1) in boxes:
        if getattr(t, "qa_allow", False):
            continue
        # 文字の外接箱は和文だと大きめ → 少し内側で判定
        mx, my = 3.0, 4.0
        for s, pts in samples:
            if len(pts) == 0:
                continue
            inside = ((pts[:, 0] > x0 + mx) & (pts[:, 0] < x1 - mx) & (pts[:, 1] > y0 + my) & (pts[:, 1] < y1 - my))
            if inside.sum() >= 2 and s.get_stroke_opacity() > 0.2 and s.get_stroke_width() > 0:
                out.append({"kind": "line_through_text", "text": str(getattr(t, "text", "?"))[:24],
                            "shape": s.__class__.__name__, "hits": int(inside.sum())})
                break
    for o in out:
        o["label"] = label
    return out
