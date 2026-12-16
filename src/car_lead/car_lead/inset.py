"""把封閉的中心線往內圈縮（平行內移）。純 numpy，不依賴 ROS，可以直接單元測試。

「內圈」= 中心線圍起來的那一側，跟行駛方向（順時針 / 逆時針）無關。
原本的 CSV 不會被改：雙車通訊照樣用它算 s / d，兩台車的賽道進度才對得起來。
"""
import math

import numpy as np

SPACING = 0.04      # m，輸出的點距（跟原本的中心線差不多）


def _closed(xy):
    xy = np.asarray(xy, dtype=float)
    if xy.ndim != 2 or len(xy) < 10:
        raise ValueError('中心線點數太少')
    return xy[:-1] if np.hypot(*(xy[0] - xy[-1])) < 1e-6 else xy


def _resample(xy, spacing=SPACING):
    """封閉曲線依弧長等距取點（不重複起點）。"""
    p = np.vstack([xy, xy[:1]])
    s = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    keep = np.concatenate([[True], np.diff(s) > 1e-9])
    p, s = p[keep], s[keep]
    n = max(20, int(round(s[-1] / spacing)))
    t = np.arange(n) * s[-1] / n
    return np.column_stack([np.interp(t, s, p[:, 0]), np.interp(t, s, p[:, 1])])


def _smooth(xy, sigma_m, spacing=SPACING):
    """封閉曲線的高斯平滑。"""
    sig = sigma_m / spacing
    k = np.arange(-int(3 * sig) - 1, int(3 * sig) + 2)
    w = np.exp(-0.5 * (k / sig) ** 2)
    w /= w.sum()
    return sum(wi * np.roll(xy, -ki, axis=0) for ki, wi in zip(k, w))


def _area(xy):
    x, y = xy[:, 0], xy[:, 1]
    return 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))


def _distance(pts, line):
    """pts 每一點到封閉折線 line 的最短距離。"""
    a, seg = line, np.roll(line, -1, axis=0) - line
    L2 = np.maximum(np.sum(seg ** 2, axis=1), 1e-12)
    out = np.empty(len(pts))
    for i, p in enumerate(pts):
        t = np.clip(np.sum((p - a) * seg, axis=1) / L2, 0.0, 1.0)
        out[i] = math.sqrt(np.min(np.sum((a + t[:, None] * seg - p) ** 2, axis=1)))
    return out


def inset_line(xy, inset):
    """回傳往內圈縮 inset 公尺後的封閉中心線（Nx2，行進方向不變）。inset = 0 原樣回傳。

    縮太多、內圈放不下時丟 ValueError。
    """
    xy = _closed(xy)
    if not math.isfinite(inset) or inset < 0:
        raise ValueError('內縮距離要是 0 以上的數字')
    if inset == 0:
        return xy
    base = _smooth(_resample(xy), 0.08)      # 先去掉小鋸齒，不然法線會亂跳
    area = _area(base)
    tan = np.roll(base, -1, axis=0) - np.roll(base, 1, axis=0)
    tan /= np.maximum(np.hypot(tan[:, 0], tan[:, 1]), 1e-9)[:, None]
    side = 1.0 if area > 0 else -1.0         # 逆時針：內側在左邊；順時針：在右邊
    moved = base + inset * side * np.column_stack([-tan[:, 1], tan[:, 0]])
    # 彎道半徑比 inset 小的地方會交叉打結：那些點離原線會比 inset 近，去掉
    moved = moved[_distance(moved, base) > inset - 0.01]
    if len(moved) < 20:
        raise ValueError(f'內縮 {inset:.2f} m 太多，內圈放不下')
    out = _resample(_smooth(_resample(moved), 0.10))
    ratio = _area(out) / area
    if not 0.02 < ratio < 1.0 or np.min(_distance(out, base)) < inset * 0.5:
        raise ValueError(f'內縮 {inset:.2f} m 太多，內圈放不下')
    return out


def min_radius(xy, span=0.20):
    """最小轉彎半徑（m），用前後 span 公尺的三點圓估計；直線回傳 inf。"""
    p = _resample(_closed(xy))
    k = max(1, int(round(span / SPACING)))
    a, c = np.roll(p, k, axis=0), np.roll(p, -k, axis=0)
    u, v, w = p - a, c - p, c - a
    cross = np.abs(u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0])
    curv = 2 * cross / np.maximum(np.hypot(*u.T) * np.hypot(*v.T) * np.hypot(*w.T), 1e-9)
    m = float(curv.max())
    return 1.0 / m if m > 1e-6 else math.inf


def wall_distance(line, walls):
    """路線到最近的牆（walls：佔據格中心 Nx2）幾公尺；沒有牆時回傳 None。"""
    if len(walls) == 0:
        return None
    return math.sqrt(min(float(np.min(np.sum((walls - p) ** 2, axis=1))) for p in np.asarray(line)))


def write_csv(path, xy):
    with open(path, 'w') as f:
        f.write('x,y\n')
        f.writelines(f'{x:.5f},{y:.5f}\n' for x, y in xy)
