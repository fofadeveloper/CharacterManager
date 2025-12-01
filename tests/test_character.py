from character import Character
# import sys
# import os
# sys.path.append(os.path.dirname(os.path.dirname(__file__)))


def test_power():
    # محاسبه قدرت
    char = Character("Hero", 5, 10)
    assert char.power() == 50


def test_to_dict():
    # تست تبدیل دیکشنری
    char = Character("Mage", 3, 20)
    res = char.to_dict()
    assert res["name"] == "Mage"
    assert res["level"] == 3
    assert res["health"] == 20
