"""
[Resolution] 1920x1080
[Hero] Quincy
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-2-4
boomer 4-0-2
desperado 0-0-0
_______________________________________
"""

from ._plan_imports import *


def play(data):
    BEGIN, END = menu_start.load(*data)
    round = BEGIN - 1
    map_start = time()
    while round < END + 1:
        round = Rounds.round_check(round, map_start, data[2])
        if round == BEGIN:
            hero = Hero(0.4143229166667, 0.4041666666667)
            dart = Monkey("dart", 0.48828125, 0.6199074074074)
        elif round == 3:
            desp = Monkey("desperado", 0.5174479166667, 0.575462962963)
        elif round == 4:
            dart2 = Monkey("dart", 0.44140625, 0.3597222222222)
        elif round == 6:
            desp2 = Monkey("desperado", 0.36640625, 0.4634259259259)
        elif round == 10:
            dart2.upgrade(["0-0-1", "0-0-2", "0-0-3"])
        elif round == 11:
            dart2.upgrade(["0-1-3", "0-2-3"])
        elif round == 14:
            dart.upgrade(["0-0-1", "0-0-2", "0-0-3"])
        elif round == 15:
            dart.upgrade(["0-1-3", "0-2-3"])
        elif round == 18:
            boomer1 = Monkey("boomer", 0.44765625, 0.5939814814815)
            boomer1.target("strong")
            boomer1.upgrade(["0-0-1", "0-0-2"])
        elif round == 21:
            boomer2 = Monkey("boomer", 0.36640625, 0.3893518518519)
            boomer2.target("strong")
            boomer2.upgrade(["0-0-1", "0-0-2"])
        elif round == 25:
            boomer1.upgrade(["1-0-2", "2-0-2", "3-0-2"])
        elif round == 27:
            boomer2.upgrade(["1-0-2", "2-0-2", "3-0-2"])
        elif round == 31:
            dart.upgrade(["0-2-4"])
        elif round == 34:
            dart2.upgrade(["0-2-4"])
        elif round == 35:
            boomer3 = Monkey("boomer", 0.5143229166667, 0.5069444444444)
            boomer3.target("close")
            boomer3.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 36:
            ability(1)
        elif round == 37:
            boomer1.upgrade(["4-0-2"])
        elif round == 39:
            boomer2.upgrade(["4-0-2"])
            boomer3.upgrade(["4-0-0"])
        elif round == 40:
            ability(1)
