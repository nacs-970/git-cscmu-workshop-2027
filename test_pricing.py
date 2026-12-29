from pricing import get_price


def test_price_when_promo_is_off(monkeypatch):
    monkeypatch.setenv("PROMO_ON", "false")
    assert get_price(100) == 100


def test_price_when_promo_is_on(monkeypatch):
    monkeypatch.setenv("PROMO_ON", "true")
    assert get_price(100) == 90
