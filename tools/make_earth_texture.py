"""実海岸線（global-land-mask: 1km 解像度の全球陸海マスク）から地球の昼面テクスチャを作る。
手書きの多角形は使わない。陸の割合を面積平均で縮小して海岸線をなめらかにし、緯度で色分けする（装飾。MODEL_NOTES 参照）。
出力: cache/earth_day.png (8192x4096, 正距円筒図法, 上が北, 左端が経度-180°)
"""
import numpy as np
from pathlib import Path
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom
from global_land_mask import globe

W, H = 8192, 4096
mask = globe._mask                      # (21600, 43200) bool, 行0=北緯90 ... 行end=南緯90, 列0=経度-180
m = (~mask).astype(np.float32)   # mask は True=海。行0=北緯90°、列0=経度-180°
# 5x5 平均 → (4320, 8640) → 目標サイズへ面積補間
m5 = m.reshape(4320, 5, 8640, 5).mean(axis=(1, 3))
im = Image.fromarray((m5 * 255).astype(np.uint8)).resize((W, H), Image.BOX)
land = np.asarray(im).astype(np.float32) / 255.0
# 行0が北なのでそのまま
lat = np.linspace(90, -90, H)[:, None] * np.ones((1, W))
lon = np.linspace(-180, 180, W)[None, :] * np.ones((H, 1))

# 色
ocean_deep = np.array([10, 52, 112]) / 255.0
ocean_shallow = np.array([38, 120, 190]) / 255.0
coast = gaussian_filter(land, sigma=14)                      # 海岸からの距離の代わり
shallow = np.clip(coast * 3.0, 0, 1)[..., None]
ocean = ocean_deep * (1 - shallow) + ocean_shallow * shallow
absl = np.abs(lat)
green = np.array([62, 140, 66]) / 255.0
tan = np.array([186, 160, 96]) / 255.0
forest = np.array([40, 105, 56]) / 255.0
desert_w = np.exp(-((absl - 24.0) / 9.0) ** 2)[..., None]    # 亜熱帯の乾燥帯っぽい色味（装飾）
veg = green * (1 - desert_w) + tan * desert_w
veg = veg * (1 - 0.4 * np.exp(-((absl - 2.0) / 9.0) ** 2)[..., None]) + forest * 0.4 * np.exp(-((absl - 2.0) / 9.0) ** 2)[..., None]
ice_w = np.clip((absl - 62.0) / 8.0, 0, 1)
greenland = ((lat > 60) & (lon > -60) & (lon < -18)).astype(np.float32)
ice_w = np.maximum(ice_w, gaussian_filter(greenland, 4) * (lat > 60))
antarctica = np.clip((-lat - 62.0) / 3.0, 0, 1)
ice_w = np.maximum(ice_w, antarctica)[..., None]
landc = veg * (1 - ice_w) + np.array([240, 245, 250]) / 255.0 * ice_w
a = land[..., None]
rgb = ocean * (1 - a) + landc * a
# 北極海・南極海の海氷（緯度で白くする）
sea_ice = np.clip((absl - 74.0) / 6.0, 0, 1)[..., None] * (1 - a)
rgb = rgb * (1 - 0.85 * sea_ice) + np.array([225, 238, 248]) / 255.0 * 0.85 * sea_ice
out = Path(__file__).resolve().parent.parent / "cache" / "earth_day.png"
out.parent.mkdir(exist_ok=True)
Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8)).save(out)
# 低解像度の陸マスク（モデルが緯度経度の陸判定に使う）
np.save(out.with_name("land_frac_1024.npy"), np.asarray(Image.fromarray((land * 255).astype(np.uint8)).resize((1024, 512), Image.BOX)))
print("saved", out)
