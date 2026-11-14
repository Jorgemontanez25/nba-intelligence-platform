from nba_intelligence.biomechanics.angles import angle_2d
from math import isclose
import pytest

def test_right_angle():
    assert isclose(angle_2d((1,0), (0,0), (0,1)), 90)

def test_straight_angle():
    assert isclose(angle_2d((-1,0), (0,0), (1,0)), 180)

def test_degenerate():
    with pytest.raises(ValueError):
        angle_2d((0,0), (0,0), (1,0))
