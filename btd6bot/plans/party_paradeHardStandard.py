"""
[Resolution] 1920x1080
[Hero] Benjamin
[Monkey Knowledge] Yes
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-3

druid 1-4-0
mermonkey 5-0-2

farm 2-0-3
spike 4-0-4
_______________________________________
Created with all monkey knowledge unlocked.
"""

from ._plan_imports import *


def play(data):
    BEGIN, END = menu_start.load(*data)
    round = BEGIN - 1
    map_start = time()
    while round < END + 1:
        round = Rounds.round_check(round, map_start, data[2])
        if round == BEGIN:
            dart1 = Monkey("dart", 0.3059895833333, 0.3921296296296)
            dart2 = Monkey("dart", 0.5591145833333, 0.6041666666667)
            dart3 = Monkey("dart", 0.25859375, 0.7476851851852)
            dart4 = Monkey("dart", 0.6111979166667, 0.2523148148148)
        elif round == 9:
            hero = Hero(0.0674479166667, 0.8402777777778)
        elif round == 11:
            druid1 = Monkey("druid", 0.66171875, 0.6023148148148)
            druid1.upgrade(["0-1-0"])
        elif round == 12:
            druid1.upgrade(["0-2-0"])
        elif round == 14:
            druid2 = Monkey("druid", 0.21484375, 0.7458333333333)
        elif round == 16:
            druid1.upgrade(["0-3-0"])
        elif round == 17:
            druid2.upgrade(["0-1-0", "0-2-0", "0-3-0"])
        elif round == 20:
            druid2.upgrade(["0-3-0"])
        elif round == 22:
            dart1.upgrade(["0-0-1", "0-0-2"])
            dart2.upgrade(["0-0-1", "0-0-2"])
            druid1.upgrade(["1-3-0"])
        elif round == 23:
            druid2.upgrade(["1-3-0"])
        elif round == 25:
            dart2.upgrade(["0-0-3"])
        elif round == 27:
            mermonkey1 = Monkey("mermonkey", 0.2127604166667, 0.5958333333333)
            mermonkey1.upgrade(["1-0-0", "2-0-0"])
        elif round == 29:
            mermonkey1.upgrade(["3-0-0", "3-0-1"])
        elif round == 31:
            spike1 = Monkey("spike", 0.6138020833333, 0.4689814814815)
        elif round == 32:
            spike1.upgrade(["0-0-1", "0-0-2"])
            spike1.target("smart")
        elif round == 37:
            mermonkey1.upgrade(["4-0-1", "4-0-2"])
        elif round == 38:
            spike2 = Monkey("spike", 0.2591145833333, 0.5921296296296)
            spike2.upgrade(["0-0-1", "0-0-2"])
            spike2.target("smart")
        elif round == 39:
            spike2.upgrade(["1-0-2"])
        elif round == 41:
            spike1.upgrade(["1-0-2", "2-0-2", "3-0-2"])
        elif round == 43:
            spike2.upgrade(["2-0-2", "2-0-3"])
        elif round == 45:
            spike2.upgrade(["2-0-4"])
            mermonkey2 = Monkey("mermonkey", 0.6643229166667, 0.4023148148148)
        elif round == 46:
            mermonkey2.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 47:
            mermonkey2.upgrade(["3-0-1", "3-0-2"])
        elif round == 49:
            mermonkey2.upgrade(["4-0-2"])
        elif round == 50:
            druid2.upgrade(["1-4-0"])
            farm1 = Monkey("farm", 0.21484375, 0.8439814814815)
            move_cursor(0.21484375, 0.8439814814815)
        elif round == 51:
            farm1.upgrade(["1-0-0", "2-0-0"])
        elif round == 53:
            farm1.upgrade(["2-0-1", "2-0-2", "2-0-3"])
        elif round == 55:
            druid1.upgrade(["1-4-0"])
            spike3 = Monkey("spike", 0.6138020833333, 0.3949074074074)
            spike3.upgrade(["0-0-1", "0-0-2"])
            spike3.target("smart")
        elif round == 57:
            spike3.upgrade(["0-0-3"])
        elif round == 58:
            spike3.upgrade(["0-0-4", "1-0-4", "2-0-4"])
        elif round == 59:
            spike4 = Monkey("spike", 0.2591145833333, 0.5180555555556)
            spike4.upgrade(["1-0-0", "2-0-0"])
        elif round == 60:
            spike4.upgrade(["2-0-1", "2-0-2"])
            spike4.target("smart")
        elif round == 61:
            spike4.upgrade(["3-0-2"])
        elif round == 64:
            spike4.upgrade(["4-0-2"])
        elif round == 66:
            spike1.upgrade(["4-0-2"])
        elif round == 75:
            mermonkey1.upgrade(["5-0-2"])
            mermonkey3 = Monkey("mermonkey", 0.6122395833333, 0.9189814814815)
            mermonkey3.upgrade(["0-0-1", "0-0-2"])
            mermonkey4 = Monkey("mermonkey", 0.6143229166667, 0.7662037037037)
            mermonkey4.upgrade(["0-0-1", "0-0-2"])
            mermonkey5 = Monkey("mermonkey", 0.70234375, 0.7615740740741)
            mermonkey5.upgrade(["0-0-1", "0-0-2"])
        elif round == 76:
            mermonkey6 = Monkey("mermonkey", 0.7643229166667, 0.5949074074074)
            mermonkey6.upgrade(["0-0-1", "0-0-2"])
            mermonkey7 = Monkey("mermonkey", 0.7638020833333, 0.4189814814815)
            mermonkey7.upgrade(["0-0-1", "0-0-2"])
            mermonkey8 = Monkey("mermonkey", 0.6674479166667, 0.2458333333333)
            mermonkey8.upgrade(["0-0-1", "0-0-2"])
