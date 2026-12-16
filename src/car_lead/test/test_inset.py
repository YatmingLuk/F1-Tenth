"""python3 -m pytest -q test   （不需要 ROS）"""
import math
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from car_lead.inset import inset_line, min_radius, wall_distance, write_csv  # noqa: E402


def circle(r=2.0, cw=True, n=300):
    a = np.arange(n) * 2 * math.pi / n * (-1 if cw else 1)
    return np.column_stack([1.0 + r * np.cos(a), r * np.sin(a)])


def area(p):
    return 0.5 * np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])


@pytest.mark.parametrize('cw', [True, False])
def test_moves_inward_and_keeps_direction(cw):
    src = circle(cw=cw)
    out = inset_line(src, 0.3)
    assert np.allclose(np.hypot(out[:, 0] - 1.0, out[:, 1]), 1.7, atol=0.02)
    assert np.sign(area(out)) == np.sign(area(src))


def test_zero_is_unchanged():
    assert np.array_equal(inset_line(circle(), 0.0), circle())


def test_tight_corner_does_not_fold():
    sq = np.array([(0, 0), (0, 3), (4, 3), (4, 0)], float)      # 順時針、直角彎
    t = np.linspace(0, 1, 60, endpoint=False)[:, None]
    src = np.vstack([a + t * (b - a) for a, b in zip(sq, np.roll(sq, -1, axis=0))])
    out = inset_line(src, 0.5)
    step = np.roll(out, -1, axis=0) - out
    turn = np.diff(np.unwrap(np.arctan2(step[:, 1], step[:, 0])))
    assert abs(turn.sum()) < 2 * math.pi + 0.2 and np.abs(turn).max() < 0.6     # 只繞一圈、沒有折返
    assert out.min() > 0.4 and out[:, 0].max() < 3.6 and out[:, 1].max() < 2.6


def test_too_much_or_invalid():
    for bad in (2.5, 5.0, -0.1, float('nan')):
        with pytest.raises(ValueError):
            inset_line(circle(), bad)


def test_radius_wall_and_csv(tmp_path):
    assert min_radius(circle(2.0)) == pytest.approx(2.0, rel=0.02)
    assert wall_distance(circle(2.0), np.array([[1.0, 1.5]])) == pytest.approx(0.5, abs=0.01)
    assert wall_distance(circle(), np.empty((0, 2))) is None
    p = tmp_path / 'a.csv'
    write_csv(p, circle())
    assert np.allclose(np.loadtxt(p, delimiter=',', skiprows=1), circle(), atol=1e-4)
