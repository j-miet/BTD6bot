"""
[Resolution] 1920x1080
[Hero] Psi
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-1
boomer 4-0-2
glue 4-2-0

sniper 3-1-2

alch 4-0-1
mermonkey 2-0-4

village 3-2-0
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
            sniper_bot1 = Monkey("sniper", 0.6455729166667, 0.7625)
        elif round == 2:
            sniper_bot2 = Monkey("sniper", 0.7174479166667, 0.8467592592593)
            sniper_bot2.target("strong")
        elif round == 4:
            sniper_bot3 = Monkey("sniper", 0.7674479166667, 0.900462962963)
        elif round == 7:
            dart_left2 = Monkey("dart", 0.33515625, 0.4550925925926)
        elif round == 8:
            dart_right2 = Monkey("dart", 0.63046875, 0.4347222222222)
        elif round == 10:
            sniper1 = Monkey("sniper", 0.4075520833333, 0.0615740740741)
        elif round == 14:
            hero = Hero(0.38359375, 0.1069444444444)
            hero.target("strong")
        elif round == 17:
            boomerang = Monkey("boomer", 0.5002604166667, 0.2550925925926)
        elif round == 18:
            boomerang.upgrade(["1-0-0", "1-0-1", "2-0-1"], cpos=(0.4252604166667, 0.275462962963))
        elif round == 20:
            sniper1.upgrade(["0-0-1"], cpos=(0.4065104166667, 0.0569444444444))
        elif round == 21:
            sniper1.upgrade(["1-0-1"], cpos=(0.48828125, 0.025462962963))
            sniper1.target("strong")
        elif round == 23:
            ability(1, 1)
            sniper1.target("first", cpos=(0.3330729166667, 0.0356481481481))
        elif round == 24:
            boomerang.upgrade(["3-0-1"], cpos=(0.4263020833333, 0.2726851851852))
        elif round == 26:
            sniper1.upgrade(["1-0-2"], cpos=(0.4106770833333, 0.0597222222222))
        elif round == 27:
            sniper2 = Monkey("sniper", 0.38984375, 0.0449074074074)
            sniper2.special(1)
        elif round == 28:
            sniper2.upgrade(["1-0-0", "1-1-0"], cpos=(0.46484375, 0.0578703703704))
        elif round == 30:
            sniper1.target("strong", cpos=(0.4106770833333, 0.0597222222222))
        elif round == 31:
            ability(1, 1)
            sniper1.target("first", cpos=(0.3330729166667, 0.0356481481481))
        elif round == 35:
            boomerang.upgrade(["4-0-1", "4-0-2"], cpos=(0.3502604166667, 0.2569444444444))
        elif round == 36:
            sniper1.upgrade(["2-0-2"], cpos=(0.4106770833333, 0.0597222222222))
        elif round == 38:
            ability(1, 1)
        elif round == 39:
            sniper1.upgrade(["3-0-2"], cpos=(0.3330729166667, 0.0356481481481))
            village = Monkey("village", 0.3731770833333, 0.125462962963)
        elif round == 40:
            ability(1, 1)
        elif round == 41:
            village.upgrade(["0-1-0", "0-2-0"], cpos=(0.5263020833333, 0.1458333333333))
        elif round == 42:
            mermonkey1 = Monkey("mermonkey", 0.3877604166667, 0.2365740740741)
        elif round == 43:
            mermonkey1.upgrade(["1-0-0", "2-0-0", "2-0-1", "2-0-2"], cpos=(0.31171875, 0.2291666666667))
        elif round == 45:
            mermonkey1.upgrade(["2-0-3"], cpos=(0.45859375, 0.2236111111111))
        elif round == 49:
            mermonkey1.upgrade(["2-0-4"], cpos=(0.4596354166667, 0.2217592592593))
            mermonkey1.special(1, 0.43984375, 0.3736111111111)
            alch1 = Monkey("alch", 0.5044270833333, 0.1976851851852)
            alch1.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-0-1"])
        elif round == 50:
            alch1.upgrade(["4-0-1"], cpos=(0.4325520833333, 0.2069444444444))
        elif round == 52:
            village.upgrade(["1-2-0", "2-2-0"], cpos=(0.4466145833333, 0.1115740740741))
        elif round == 53:
            glue = Monkey("glue", 0.5388020833333, 0.2069444444444)
        elif round == 54:
            glue.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0"], cpos=(0.4669270833333, 0.2236111111111))
        elif round == 55:
            glue.upgrade(["3-2-0"], cpos=(0.39296875, 0.2032407407407))
        elif round == 57:
            ability(1, 4)
            glue.upgrade(["4-2-0"], cpos=(0.5419270833333, 0.2050925925926))
        elif round == 58:
            village.upgrade(["3-2-0"], cpos=(0.4533854166667, 0.149537037037))
