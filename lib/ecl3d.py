"""日食・月食の3D図の部品（円錐の半透明メッシュなど）。数値は model.astro.EclipseGeom の比から計算する。"""
import math
import numpy as np


def cone_mesh(p0, u, r0, r1, length, n=56):
    """p0 から方向 u（単位ベクトル）へ length 進む円錐台。半径は r0 → r1。三角形 (M,3,3) を返す。"""
    u = np.asarray(u, float) / np.linalg.norm(u)
    a = np.cross(u, [0, 0, 1.0])
    if np.linalg.norm(a) < 1e-6:
        a = np.cross(u, [0, 1.0, 0])
    a /= np.linalg.norm(a)
    b = np.cross(u, a)
    t = np.linspace(0, 2 * math.pi, n + 1)
    c0 = np.asarray(p0, float)[None, :] + r0 * (np.cos(t)[:, None] * a[None, :] + np.sin(t)[:, None] * b[None, :])
    c1 = (np.asarray(p0, float) + u * length)[None, :] + r1 * (np.cos(t)[:, None] * a[None, :] + np.sin(t)[:, None] * b[None, :])
    tris = []
    for i in range(n):
        tris.append([c0[i], c0[i + 1], c1[i]])
        tris.append([c0[i + 1], c1[i + 1], c1[i]])
    return np.array(tris)


def circle_pts(c, u, r, n=96):
    """c を中心に、u に垂直な面の円（半径 r）。"""
    u = np.asarray(u, float) / np.linalg.norm(u)
    a = np.cross(u, [0, 0, 1.0])
    if np.linalg.norm(a) < 1e-6:
        a = np.cross(u, [0, 1.0, 0])
    a /= np.linalg.norm(a)
    b = np.cross(u, a)
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.asarray(c, float)[None, :] + r * (np.cos(t)[:, None] * a[None, :] + np.sin(t)[:, None] * b[None, :])
