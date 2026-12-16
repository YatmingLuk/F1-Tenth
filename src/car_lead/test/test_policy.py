"""python3 -m pytest -q test   （不需要 ROS）"""
import math
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from car_lead.policy import (PolicyConfig, Ramp, SpeedPolicy, front_min_range, wrap_angle)  # noqa: E402


def steady(policy, t=0.0):
    """先讓通訊連續正常超過 peer_recover_s。"""
    policy.update(t, True, True)
    return policy.update(t + policy.cfg.peer_recover_s + 0.01, True, True)


def test_cruise_when_link_ok():
    p = SpeedPolicy(PolicyConfig(cruise_speed=0.5, max_speed=0.6))
    assert steady(p) == (0.5, 'cruise', '')


def test_cruise_never_exceeds_max_speed():
    p = SpeedPolicy(PolicyConfig(cruise_speed=0.9, max_speed=0.6))
    assert steady(p)[0] == 0.6


def test_peer_lost_stop_ignore():
    for mode, want in (('stop', 0.0), ('ignore', 0.5)):
        p = SpeedPolicy(PolicyConfig(peer_lost_mode=mode))
        v, m, why = p.update(10.0, False, None)
        assert v == want
        assert m == {'stop': 'peer_stop', 'ignore': 'cruise'}[mode]
        assert (why == '對方離線') == (mode != 'ignore')


def test_map_mismatch_counts_as_lost():
    p = SpeedPolicy(PolicyConfig(peer_lost_mode='stop'))
    p.update(0.0, True, True)
    v, m, why = p.update(5.0, True, False)
    assert (v, m) == (0.0, 'peer_stop') and '地圖' in why


def test_recovery_needs_steady_link():
    p = SpeedPolicy(PolicyConfig(peer_lost_mode='stop', peer_recover_s=1.0))
    assert p.update(0.0, False)[1] == 'peer_stop'
    assert p.update(0.1, True, True)[1] == 'peer_stop'      # 剛恢復
    assert p.update(0.6, True, True)[1] == 'peer_stop'
    assert p.update(0.7, False)[1] == 'peer_stop'                    # 又斷：重新計時
    assert p.update(0.8, True, True)[1] == 'peer_stop'
    assert p.update(1.5, True, True)[1] == 'peer_stop'
    assert p.update(1.9, True, True)[1] == 'cruise'


def test_no_yield_settings_left():
    """前車不降速、不讓車：沒有相關設定，舊 GUI 存檔或 /lead/config 送來也不會生效。"""
    c = PolicyConfig().updated({'yield_enable': True, 'yield_on_request': True, 'yield_factor': 0.5})
    assert c == PolicyConfig()
    assert steady(SpeedPolicy(c)) == (c.cruise_speed, 'cruise', '')
    with pytest.raises(ValueError):
        c.updated({'peer_lost_mode': 'slow'})


def test_ramp_limits_accel_and_decel():
    r = Ramp()
    for _ in range(20):                      # 1 秒，加速度 0.3
        v = r.step(0.5, 0.05, 0.3, 0.5)
    assert v == pytest.approx(0.3)
    for _ in range(40):
        v = r.step(0.5, 0.05, 0.3, 0.5)
    assert v == pytest.approx(0.5)
    v = r.step(0.0, 0.05, 0.3, 0.5)
    assert v == pytest.approx(0.475)         # 一步最多降 0.025
    for _ in range(30):
        v = r.step(0.0, 0.05, 0.3, 0.5)
    assert v == 0.0


def test_ramp_ignores_huge_dt():
    r = Ramp()
    assert r.step(1.0, 5.0, 0.3, 0.5) == pytest.approx(0.06)


def test_config_update_validates():
    c = PolicyConfig()
    n = c.updated({'cruise_speed': 0.4, 'peer_lost_mode': 'ignore', 'unknown': 1})
    assert (n.cruise_speed, n.peer_lost_mode) == (0.4, 'ignore')
    assert c.cruise_speed == 0.5             # 原本的不變
    for bad in ({'cruise_speed': 'fast'}, {'cruise_speed': True},
                {'peer_lost_mode': 'fly'}, {'accel': 0}, {'max_speed': 9.0},
                {'cruise_speed': float('nan')}):
        with pytest.raises(ValueError):
            c.updated(bad)


def test_front_min_range():
    n = 181                                  # -90° ~ +90°，每度一點
    inc = math.radians(1.0)
    r = [2.0] * n
    assert front_min_range(r, -math.pi / 2, inc, math.radians(12)) == 2.0
    r[90] = 0.2                              # 正前方 1 個雜點：忽略
    assert front_min_range(r, -math.pi / 2, inc, math.radians(12)) == 2.0
    r[88] = r[89] = r[91] = 0.25             # 一小片障礙
    assert front_min_range(r, -math.pi / 2, inc, math.radians(12)) == 0.25
    r = [2.0] * n
    r[10] = r[11] = r[12] = r[13] = 0.1      # 側面的牆不算
    assert front_min_range(r, -math.pi / 2, inc, math.radians(12)) == 2.0
    assert front_min_range([float('inf'), float('nan'), 0.0], 0.0, 0.01, 1.0) == float('inf')


def test_wrap_angle():
    assert wrap_angle(math.radians(190)) == pytest.approx(math.radians(-170))
    assert wrap_angle(math.radians(-190)) == pytest.approx(math.radians(170))
