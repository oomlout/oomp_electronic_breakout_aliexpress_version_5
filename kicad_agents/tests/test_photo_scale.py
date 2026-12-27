import pytest

from kicad_agents.photo_scale import row_check, scale


def test_straight_on_scaling_and_mirroring():
    size, bounds = [20, 15], [10, 20, 210, 95]
    scales, points = scale(size, bounds, [(30, 30), (50, 30), (80, 31)])
    assert scales == (.1, .2)
    assert points == [(2, 2), (4, 2), (7, 2.2)]
    gaps, spread = row_check(points, "x")
    assert gaps == [2, 3] and spread == pytest.approx(.2)
    assert scale(size, bounds, [(190, 30), (170, 30), (140, 31)], True)[1] == points
    with pytest.raises(ValueError, match="order"):
        row_check(points[::-1], "x")
    with pytest.raises(ValueError, match="outside"):
        scale(size, bounds, [(0, 20)])
    with pytest.raises(ValueError, match="positive"):
        scale(size, [10, 10, 10, 100], [])
