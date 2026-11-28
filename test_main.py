from main import calculate_adr, calculate_win_rate
import pytest
from main import calculate_average

def test_calculate_adr():
    assert calculate_adr(1800, 24) == 75.0


def test_win_rate_with_no_matches():
    assert calculate_win_rate([]) == 0.0


def test_win_rate_with_one_win_and_one_loss():
    matches = [{"result": "win"}, {"result": "loss"}]
    assert calculate_win_rate(matches) == 50.0


def test_win_rate_two_wins_in_three():
    matches = [{"result": "win"}, {"result": "win"}, {"result": "loss"}]
    assert calculate_win_rate(matches) == pytest.approx(66.67, abs=0.01)

def test_calculate_average():
    matches = [{"adr": "80"}, {"adr": "60"}]
    assert calculate_average(matches, "adr") == 70.0


def test_calculate_average_with_no_matches():
    assert calculate_average([], "adr") == 0.0