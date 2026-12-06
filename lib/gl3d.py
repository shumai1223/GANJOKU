"""OpenGL（EGL・ソフトウェア描画 llvmpipe）による 3D 描画層。Manim の Cairo 描画に ImageMobject として重ねる。

- 照明付きの球（細かい三角形分割）：地球（実海岸線テクスチャ＋太陽光による昼夜）、月（太陽光で位相が決まる）、太陽、惑星。
- 星空：実在の恒星（Hipparcos 番号つきカタログ）の点＋星座線（実データ）。
- 太い線・半透明の面（本影・半影のコーンなど）は深度テストつきで描く → 球の裏にある線は自動で隠れる。
- 文字は Manim 側（Cairo）。3D の位置→画面座標は Camera.project() で出し、ビルボードラベルとして置く。
"""
from __future__ import annotations
import math
from pathlib import Path
import numpy as np
import moderngl
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
W, H = 1920, 1080

_VS_SPHERE = """
#version 330
uniform mat4 mvp; uniform mat4 model;
in vec3 in_pos; in vec2 in_uv;
out vec3 v_n; out vec2 v_uv; out vec3 v_w;
void main(){
    v_n = normalize(mat3(model) * in_pos);
    v_w = (model * vec4(in_pos,1.0)).xyz;
    v_uv = in_uv;
    gl_Position = mvp * vec4(in_pos,1.0);
}
"""

_FS_COMMON = """
#version 330
uniform vec3 sun_dir; uniform vec3 cam_pos; uniform int mode; uniform vec3 base_color;
uniform sampler2D tex0; uniform float ambient; uniform float rim_k;
in vec3 v_n; in vec2 v_uv; in vec3 v_w; out vec4 f_color;
float hash(vec3 p){ p = fract(p*0.3183099+vec3(.1,.2,.3)); p*=17.0; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float vnoise(vec3 x){ vec3 i=floor(x), f=fract(x); f=f*f*(3.0-2.0*f);
  return mix(mix(mix(hash(i+vec3(0,0,0)),hash(i+vec3(1,0,0)),f.x),mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x),f.y),
             mix(mix(hash(i+vec3(0,0,1)),hash(i+vec3(1,0,1)),f.x),mix(hash(i+vec3(0,1,1)),hash(i+vec3(1,1,1)),f.x),f.y),f.z); }
float fbm(vec3 p){ float a=0.5, s=0.0; for(int i=0;i<5;i++){ s+=a*vnoise(p); p*=2.03; a*=0.5;} return s; }
void main(){
    vec3 n = normalize(v_n);
    vec3 L = normalize(sun_dir);
    vec3 V = normalize(cam_pos - v_w);
    float ndl = dot(n, L);
    float day = smoothstep(-0.03, 0.12, ndl);
    vec3 col;
    if(mode==1){            // 地球
        vec3 t = texture(tex0, v_uv).rgb;
        float ocean = step(t.r*1.4, t.b) * step(0.25, t.b);
        vec3 lit = t * (0.18 + 0.95*max(ndl,0.0));
        vec3 R = reflect(-L, n);
        float spec = pow(max(dot(R, V),0.0), 60.0) * 0.55 * ocean * day;
        vec3 night = t * vec3(0.07,0.10,0.19);
        col = mix(night, lit, day) + spec;
        float rim = pow(1.0 - max(dot(n,V),0.0), 3.0);
        col += vec3(0.25,0.5,1.0) * rim * 0.35 * (0.25 + 0.75*day);
    } else if(mode==2){     // 月（白〜灰。太陽光で位相）
        float m = fbm(n*3.2) ;
        float c = fbm(n*14.0);
        vec3 albedo = mix(vec3(0.46,0.46,0.48), vec3(0.80,0.79,0.77), smoothstep(0.35,0.65,m)) * (0.88+0.24*c);
        float k = max(ndl,0.0);
        col = albedo * (ambient + 1.05*k) * mix(0.0,1.0,smoothstep(-0.02,0.08,ndl)) + albedo*ambient*(1.0-day)*0.5;
    } else if(mode==3){     // 太陽（自己発光・周辺減光）
        float mu = max(dot(n,V),0.0);
        col = base_color * (0.55 + 0.45*pow(mu,0.6));
    } else {                // 一般の惑星（橙の金星など）
        float k = max(ndl,0.0);
        float c = fbm(n*6.0);
        col = base_color * (0.9+0.2*c) * (ambient*0.6 + 1.0*k) * day + base_color*ambient*0.35*(1.0-day);
    }
    f_color = vec4(col, 1.0);
}
"""

_VS_FLAT = """
#version 330
in vec3 in_pos; in vec4 in_col;
out vec4 v_col;
void main(){ gl_Position = vec4(in_pos, 1.0); v_col = in_col; }
"""
_FS_FLAT = """
#version 330
in vec4 v_col; out vec4 f_color;
void main(){ f_color = v_col; }
"""

_VS_STAR = """
#version 330
uniform mat4 mvp; uniform float size_scale;
in vec3 in_pos; in vec4 in_col; in float in_size;
out vec4 v_col;
void main(){ gl_Position = mvp*vec4(in_pos,1.0); gl_PointSize = in_size*size_scale; v_col = in_col; }
"""
_FS_STAR = """
#version 330
in vec4 v_col; out vec4 f_color;
void main(){
    vec2 d = gl_PointCoord*2.0-1.0; float r = dot(d,d);
    if(r>1.0) discard;
    float a = pow(1.0-r, 1.6);
    f_color = vec4(v_col.rgb*a, a*v_col.a);
}
"""


def _look_at(eye, target, up):
    f = target - eye
    f = f / np.linalg.norm(f)
    s = np.cross(f, up)
    s = s / np.linalg.norm(s)
    u = np.cross(s, f)
    m = np.eye(4)
    m[0, :3], m[1, :3], m[2, :3] = s, u, -f
    m[:3, 3] = -m[:3, :3] @ eye
    return m


def _perspective(fov_deg, aspect, near, far):
    f = 1.0 / math.tan(math.radians(fov_deg) / 2)
    m = np.zeros((4, 4))
    m[0, 0] = f / aspect
    m[1, 1] = f
    m[2, 2] = (far + near) / (near - far)
    m[2, 3] = 2 * far * near / (near - far)
    m[3, 2] = -1
    return m


class Camera:
    """透視投影カメラ。project() は Manim 座標（フレーム幅 14.22×高さ 8）を返す。"""

    def __init__(self, pos, target=(0, 0, 0), up=(0, 0, 1), fov=40.0, near=0.05, far=400.0, aspect=16 / 9,
                 shift=(0.0, 0.0)):
        self.shift = shift          # レンズシフト（NDC。+y で画面中心の絵が上へ寄る）
        self.pos = np.array(pos, float)
        self.target = np.array(target, float)
        self.up = np.array(up, float)
        self.fov, self.near, self.far, self.aspect = fov, near, far, aspect

    @property
    def view(self):
        return _look_at(self.pos, self.target, self.up)

    @property
    def proj(self):
        m = _perspective(self.fov, self.aspect, self.near, self.far)
        m[0, :] += self.shift[0] * m[3, :]
        m[1, :] += self.shift[1] * m[3, :]
        return m

    @property
    def vp(self):
        return self.proj @ self.view

    def clip(self, pts):
        p = np.atleast_2d(np.asarray(pts, float))
        return (self.vp @ np.c_[p, np.ones(len(p))].T).T

    def project(self, pts):
        """world (N,3) → (x, y, visible_in_front, depth) の Manim 座標。"""
        c = self.clip(pts)
        w = c[:, 3]
        ok = w > self.near
        ndc = c[:, :3] / np.where(np.abs(w) < 1e-9, 1e-9, w)[:, None]
        return ndc[:, 0] * 7.1111, ndc[:, 1] * 4.0, ok, w

    def project1(self, p):
        x, y, ok, w = self.project(p)
        return float(x[0]), float(y[0]), bool(ok[0]), float(w[0])

    def right(self):
        f = self.target - self.pos
        s = np.cross(f / np.linalg.norm(f), self.up)
        return s / np.linalg.norm(s)


def rot_z(a_deg):
    a = math.radians(a_deg)
    c, s = math.cos(a), math.sin(a)
    m = np.eye(4)
    m[:2, :2] = [[c, -s], [s, c]]
    return m


def rot_from_z_to(axis):
    """z 軸を単位ベクトル axis へ回す 4x4 回転行列。"""
    z = np.array([0, 0, 1.0])
    a = np.asarray(axis, float)
    a = a / np.linalg.norm(a)
    v = np.cross(z, a)
    c = float(np.dot(z, a))
    m = np.eye(4)
    if np.linalg.norm(v) < 1e-12:
        if c < 0:
            m[1, 1] = m[2, 2] = -1
        return m
    vx = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    R = np.eye(3) + vx + vx @ vx * (1 / (1 + c))
    m[:3, :3] = R
    return m


def translate(p):
    m = np.eye(4)
    m[:3, 3] = p
    return m


def scale(s):
    m = np.eye(4)
    m[0, 0] = m[1, 1] = m[2, 2] = s
    return m


def _uv_sphere(nu=256, nv=128):
    lon = np.linspace(-np.pi, np.pi, nu + 1)
    lat = np.linspace(np.pi / 2, -np.pi / 2, nv + 1)
    LON, LAT = np.meshgrid(lon, lat)
    x = np.cos(LAT) * np.cos(LON)
    y = np.cos(LAT) * np.sin(LON)
    z = np.sin(LAT)
    u = (LON + np.pi) / (2 * np.pi)
    v = (np.pi / 2 - LAT) / np.pi
    verts = np.stack([x, y, z, u, v], -1).reshape(-1, 5).astype("f4")   # テクスチャは上(北)の行が先頭 → v=0 が北
    idx = []
    for j in range(nv):
        for i in range(nu):
            a = j * (nu + 1) + i
            b = a + 1
            c = a + (nu + 1)
            d = c + 1
            idx += [a, c, b, b, c, d]
    return verts, np.array(idx, dtype="i4")


class GL:
    """1つの描画面。begin → 描画呼び出し → end で RGBA 画像(H,W,4,uint8) を得る。"""

    def __init__(self, width=W, height=H, samples=4, sphere_res=(256, 128)):
        self.w, self.h = width, height
        self.ctx = moderngl.create_standalone_context(backend="egl")
        ctx = self.ctx
        self.fbo_ms = ctx.framebuffer(ctx.renderbuffer((width, height), samples=samples),
                                      ctx.depth_renderbuffer((width, height), samples=samples))
        self.fbo = ctx.framebuffer(ctx.renderbuffer((width, height)))
        self.p_sphere = ctx.program(vertex_shader=_VS_SPHERE, fragment_shader=_FS_COMMON)
        self.p_flat = ctx.program(vertex_shader=_VS_FLAT, fragment_shader=_FS_FLAT)
        self.p_star = ctx.program(vertex_shader=_VS_STAR, fragment_shader=_FS_STAR)
        v, i = _uv_sphere(*sphere_res)
        self.sph_vbo = ctx.buffer(v.tobytes())
        self.sph_ibo = ctx.buffer(i.tobytes())
        self.sph_vao = ctx.vertex_array(self.p_sphere, [(self.sph_vbo, "3f 2f", "in_pos", "in_uv")], self.sph_ibo)
        self._tex = {}
        self.cam: Camera | None = None
        ctx.enable(moderngl.PROGRAM_POINT_SIZE)

    # ---- テクスチャ ----
    def texture(self, path):
        path = str(path)
        if path not in self._tex:
            im = Image.open(path).convert("RGB")
            t = self.ctx.texture(im.size, 3, im.tobytes())
            t.build_mipmaps()
            t.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR)
            t.anisotropy = 8.0
            t.repeat_x = True
            t.repeat_y = False
            self._tex[path] = t
        return self._tex[path]

    # ---- フレーム ----
    def begin(self, cam: Camera, bg=(0.012, 0.016, 0.03)):
        self.cam = cam
        self.fbo_ms.use()
        self.ctx.viewport = (0, 0, self.w, self.h)
        self.ctx.clear(*bg, 1.0, depth=1.0)
        self.ctx.enable(moderngl.DEPTH_TEST)
        self.ctx.disable(moderngl.BLEND)

    def end(self) -> np.ndarray:
        self.ctx.copy_framebuffer(self.fbo, self.fbo_ms)
        raw = self.fbo.read(components=4, alignment=1)
        arr = np.frombuffer(raw, dtype=np.uint8).reshape(self.h, self.w, 4)[::-1]
        return np.ascontiguousarray(arr)

    # ---- 部品 ----
    def stars(self, dirs, colors, sizes, radius=120.0, alpha=1.0, size_scale=1.0):
        """恒星の点。dirs: (N,3) 単位ベクトル、colors: (N,3) 0-1、sizes: (N,) px。"""
        ctx = self.ctx
        n = len(dirs)
        data = np.zeros((n, 8), "f4")
        data[:, :3] = np.asarray(dirs) * radius
        data[:, 3:6] = colors
        data[:, 6] = alpha
        data[:, 7] = sizes
        vbo = ctx.buffer(data.tobytes())
        vao = ctx.vertex_array(self.p_star, [(vbo, "3f 4f 1f", "in_pos", "in_col", "in_size")])
        self.p_star["mvp"].write(self.cam.vp.T.astype("f4").tobytes())
        self.p_star["size_scale"].value = size_scale * (self.h / 1080.0)
        ctx.disable(moderngl.DEPTH_TEST)
        ctx.enable(moderngl.BLEND)
        ctx.blend_func = moderngl.ONE, moderngl.ONE
        vao.render(moderngl.POINTS)
        ctx.disable(moderngl.BLEND)
        ctx.enable(moderngl.DEPTH_TEST)
        vbo.release(); vao.release()

    def sphere(self, center, radius, mode="planet", color=(1, 1, 1), model_rot=None, sun_dir=(1, 0, 0),
               texture=None, ambient=0.05):
        """照明つきの球。mode: earth / moon / sun / planet。model_rot: 4x4（自転・地軸の傾き）。"""
        modes = {"earth": 1, "moon": 2, "sun": 3, "planet": 0}
        R = np.eye(4) if model_rot is None else model_rot
        M = translate(center) @ R @ scale(radius)
        mvp = self.cam.vp @ M
        p = self.p_sphere
        p["mvp"].write(mvp.T.astype("f4").tobytes())
        p["model"].write((translate(center) @ R).T.astype("f4").tobytes())
        p["sun_dir"].value = tuple(float(x) for x in np.asarray(sun_dir) / np.linalg.norm(sun_dir))
        p["cam_pos"].value = tuple(float(x) for x in self.cam.pos)
        p["mode"].value = modes[mode]
        p["base_color"].value = tuple(float(c) for c in color)
        p["ambient"].value = ambient
        if texture is not None:
            self.texture(texture).use(0)
            p["tex0"].value = 0
        self.ctx.enable(moderngl.DEPTH_TEST)
        self.sph_vao.render()

    def _flat(self, verts_ndc, mode, depth_write=True, blend=False):
        ctx = self.ctx
        vbo = ctx.buffer(verts_ndc.astype("f4").tobytes())
        vao = ctx.vertex_array(self.p_flat, [(vbo, "3f 4f", "in_pos", "in_col")])
        if blend:
            ctx.enable(moderngl.BLEND)
            ctx.blend_func = moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA
        ctx.depth_mask = depth_write
        vao.render(mode)
        ctx.depth_mask = True
        ctx.disable(moderngl.BLEND)
        vbo.release(); vao.release()

    def polyline(self, pts, color=(1, 1, 1), width=3.0, alpha=1.0, closed=False, depth=True):
        """太い線（画面空間で幅 width px の帯）。深度テストつき。pts: (N,3) world。"""
        pts = np.asarray(pts, float)
        if closed:
            pts = np.vstack([pts, pts[:1]])
        c = self.cam.clip(pts)
        n = len(c)
        quads = []
        col = np.array([*color, alpha], "f4")
        for i in range(n - 1):
            a, b = c[i], c[i + 1]
            # near 平面でクリップ
            if a[3] <= self.cam.near and b[3] <= self.cam.near:
                continue
            if a[3] <= self.cam.near:
                t = (self.cam.near - a[3]) / (b[3] - a[3]); a = a + (b - a) * t
            elif b[3] <= self.cam.near:
                t = (self.cam.near - b[3]) / (a[3] - b[3]); b = b + (a - b) * t
            pa, pb = a[:3] / a[3], b[:3] / b[3]
            d = np.array([(pb[0] - pa[0]) * self.w / 2, (pb[1] - pa[1]) * self.h / 2])
            L = np.hypot(*d)
            if L < 1e-9:
                continue
            nrm = np.array([-d[1], d[0]]) / L * (width * (self.h / 1080.0) / 2)
            off = np.array([nrm[0] / (self.w / 2), nrm[1] / (self.h / 2), 0.0])
            zb = -1e-4 if depth else 0.0
            v = [pa - off, pa + off, pb + off, pa - off, pb + off, pb - off]
            for q in v:
                quads.append([q[0], q[1], q[2] + zb, *col])
        if not quads:
            return
        arr = np.array(quads, "f4")
        if not depth:
            self.ctx.disable(moderngl.DEPTH_TEST)
        self._flat(arr, moderngl.TRIANGLES, depth_write=False, blend=True)
        self.ctx.enable(moderngl.DEPTH_TEST)

    def mesh(self, tris, color=(1, 1, 1), alpha=0.3, depth_test=True):
        """半透明の三角形群（影のコーンなど）。tris: (M,3,3) world。深度は書かない。"""
        tris = np.asarray(tris, float).reshape(-1, 3)
        c = self.cam.clip(tris)
        ok = (c[:, 3] > self.cam.near).reshape(-1, 3).all(axis=1)
        c = c.reshape(-1, 3, 4)[ok].reshape(-1, 4)
        if len(c) == 0:
            return
        ndc = c[:, :3] / c[:, 3:4]
        arr = np.c_[ndc, np.tile([*color, alpha], (len(ndc), 1))].astype("f4")
        if not depth_test:
            self.ctx.disable(moderngl.DEPTH_TEST)
        self._flat(arr, moderngl.TRIANGLES, depth_write=False, blend=True)
        self.ctx.enable(moderngl.DEPTH_TEST)

    def glow(self, center, size_px, color=(1, 0.9, 0.5), alpha=0.5):
        """加算の円形ハロー（太陽の周りなど）。"""
        self.stars(np.array([center], float) / (np.linalg.norm(center) + 1e-9), np.array([color]) * alpha,
                   np.array([size_px]), radius=float(np.linalg.norm(center)) if np.linalg.norm(center) > 0 else 1.0)


# ---------------------------------------------------------------- 星空データ
_STARS = None


def load_sky():
    """data/raw の d3-celestial（Hipparcos 番号つき恒星と星座線）を読む。
    戻り値: dict(ra, dec, mag, bv, hip, lines={abbr: [ [(ra,dec),...], ...]})"""
    global _STARS
    if _STARS is not None:
        return _STARS
    import json
    d = ROOT / "data" / "raw"
    st = json.loads((d / "stars.6.json").read_text())["features"]
    ra, dec, mag, bv, hip = [], [], [], [], []
    for f in st:
        lon, lat = f["geometry"]["coordinates"]
        ra.append(lon % 360.0); dec.append(lat); mag.append(f["properties"]["mag"])
        try:
            bv.append(float(f["properties"]["bv"]))
        except Exception:
            bv.append(0.6)
        hip.append(f["id"])
    ln = json.loads((d / "constellations.lines.json").read_text())["features"]
    lines = {f["id"]: [[(p[0] % 360.0, p[1]) for p in seg] for seg in f["geometry"]["coordinates"]] for f in ln}
    _STARS = dict(ra=np.array(ra), dec=np.array(dec), mag=np.array(mag), bv=np.array(bv), hip=np.array(hip), lines=lines)
    return _STARS


def bv_to_rgb(bv):
    """B−V 色指数 → 見た目の色（青白〜橙）。"""
    bv = np.clip(np.asarray(bv, float), -0.3, 1.8)
    t = (bv + 0.3) / 2.1
    r = np.interp(t, [0, 0.3, 0.5, 1], [0.62, 0.95, 1.0, 1.0])
    g = np.interp(t, [0, 0.3, 0.5, 1], [0.75, 0.95, 0.9, 0.62])
    b = np.interp(t, [0, 0.3, 0.5, 1], [1.0, 1.0, 0.8, 0.45])
    return np.stack([r, g, b], -1)
