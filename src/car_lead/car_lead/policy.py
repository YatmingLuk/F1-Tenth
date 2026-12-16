"""前車（被超車的那台）的速度策略。純邏輯，不依賴 ROS，可以直接單元測試。

設計依據（跟後車 car_overtake 的作者確認過，2026-12-10）：
  - 後車每 0.1 秒用「前車當下的實測車速」往前預測約 2 秒，把前車當成等速、沿中心線行駛。
    所以前車要：貼著中心線、速度平順、不要橫向讓路、不要急煞、不要來回抖動。
  - 前車不降速、不讓車：不管後車是跟車還是超車中，都維持巡航速度。
  - 通訊斷線時：前車平順減速到停，停在中心線上；後車那邊 0.5 秒沒收到也會停。
  - 後車目前不讀前車的狀態碼，只顯示在它的 GUI；這裡送 0 / 255 純粹是給人看的。

輸出只有「目標速度」。轉向永遠照 Pure Pursuit（沿中心線），這裡不碰。
"""
import math
from dataclasses import dataclass, fields

# car_v2v 的狀態碼（protocol.STATE_NAMES）
V2V_NORMAL, V2V_REQUEST, V2V_YIELDING, V2V_OVERTAKING, V2V_DONE, V2V_STOP = 0, 1, 2, 3, 4, 255

PEER_LOST_MODES = ('stop', 'ignore')


@dataclass
class PolicyConfig:
    cruise_speed: float = 0.5       # m/s，前車巡航速度（後車建議 0.5，之後最多 0.6）
    max_speed: float = 0.6          # m/s，硬上限；cruise_speed 不會超過它
    accel: float = 0.3              # m/s²，加速度上限
    decel: float = 0.5              # m/s²，減速度上限（平順停車、調低巡航速度時）
    peer_lost_mode: str = 'stop'    # 對方離線或地圖不一致時：stop 平順停車、ignore 不管（單車測試）
    peer_recover_s: float = 1.0     # 通訊恢復後要連續正常這麼久才回到巡航（避免斷斷續續時速度抖動）

    def validate(self):
        if self.peer_lost_mode not in PEER_LOST_MODES:
            raise ValueError(f'peer_lost_mode 要是 {" / ".join(PEER_LOST_MODES)}')
        if not 0.0 < self.max_speed <= 3.0:
            raise ValueError('max_speed 要在 0 ~ 3 m/s')
        if not 0.0 <= self.cruise_speed <= 3.0:
            raise ValueError('cruise_speed 要在 0 ~ 3 m/s')
        if self.accel <= 0 or self.decel <= 0:
            raise ValueError('accel / decel 要大於 0')
        if self.peer_recover_s < 0:
            raise ValueError('peer_recover_s 不能是負的')
        return self

    def updated(self, changes):
        """回傳套用 changes（dict）後的新設定；不認得的鍵忽略，型別或範圍不對就丟 ValueError。"""
        new = PolicyConfig(**{f.name: getattr(self, f.name) for f in fields(self)})
        for f in fields(self):
            if f.name not in changes:
                continue
            v = changes[f.name]
            if f.type is bool or isinstance(getattr(self, f.name), bool):
                if not isinstance(v, bool):
                    raise ValueError(f'{f.name} 要是 true / false')
            elif isinstance(getattr(self, f.name), float):
                if isinstance(v, bool) or not isinstance(v, (int, float)) or v != v:
                    raise ValueError(f'{f.name} 要是數字')
                v = float(v)
            else:
                v = str(v)
            setattr(new, f.name, v)
        return new.validate()


class SpeedPolicy:
    """每個控制週期呼叫一次 update()，回傳 (目標速度, 模式, 原因)。

    模式：cruise 巡航、peer_stop 對方離線停車。對方的狀態和距離不影響速度（不降速、不讓車）。
    """

    def __init__(self, cfg=None):
        self.cfg = (cfg or PolicyConfig()).validate()
        self._ok_since = None

    def reset(self):
        self._ok_since = None

    def update(self, now, peer_alive, map_match=None):
        """
        now：單調時間（秒）
        peer_alive：/v2v/peer_alive
        map_match：/v2v/opponent 的 map_match（False = 兩台地圖不同，對方的位置不能用）
        """
        c = self.cfg
        cruise = min(c.cruise_speed, c.max_speed)
        link_ok = bool(peer_alive) and map_match is not False
        if link_ok:
            if self._ok_since is None:
                self._ok_since = now
        else:
            self._ok_since = None
        steady = link_ok and now - self._ok_since >= c.peer_recover_s

        if not steady and c.peer_lost_mode != 'ignore':
            if not peer_alive:
                why = '對方離線'
            elif map_match is False:
                why = '兩台的地圖不一樣'
            else:
                why = '通訊剛恢復，確認中'
            return 0.0, 'peer_stop', why

        return cruise, 'cruise', ''


class Ramp:
    """加減速限制：輸出速度每秒最多增加 accel、減少 decel。"""

    def __init__(self):
        self.v = 0.0

    def reset(self):
        self.v = 0.0

    def step(self, target, dt, accel, decel):
        dt = max(0.0, min(dt, 0.2))     # 計時器卡住時不要一次跳太多
        if target > self.v:
            self.v = min(target, self.v + accel * dt)
        else:
            self.v = max(target, self.v - decel * dt)
        return self.v


def front_min_range(ranges, angle_min, angle_increment, half_angle, range_min=0.02, offset=0.0, skip=2):
    """正前方 ±half_angle（rad）內的最近距離；忽略最近的 skip 個點（雜點）。沒有有效點回傳 inf。

    ranges 可以是 list 或 numpy array。offset：雷達裝歪時的補償（rad）。
    """
    vals = []
    for i, r in enumerate(ranges):
        a = angle_min + i * angle_increment - offset
        if abs(a) <= half_angle and r == r and r > range_min and r != float('inf'):
            vals.append(r)
    if not vals:
        return float('inf')
    vals.sort()
    return float(vals[min(skip, len(vals) - 1)])


def wrap_angle(a):
    return (a + math.pi) % (2 * math.pi) - math.pi
