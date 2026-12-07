from coolfit.model import temperature


def test_starts_at_initial_temperature():
    assert temperature(0.0, 0.1, 90.0) == 90.0
