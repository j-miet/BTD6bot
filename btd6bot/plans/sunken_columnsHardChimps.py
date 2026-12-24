"""
[Resolution] 1920x1080
[Hero] Sauda
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0
glue 0-2-4

sniper 2-5-5

alch 5-2-0

village 2-0-2
engineer 0-3-0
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
            dart1 = Monkey("dart", 0.34765625, 0.1041666666667)
            dart2 = Monkey("dart", 0.52265625, 0.0939814814815)
            dart3 = Monkey("dart", 0.34453125, 0.8569444444444)
        elif round == 8:
            sniper1 = Monkey("sniper", 0.53203125, 0.9662037037037)
            sniper1.target("strong")
        elif round == 11:
            hero = Hero(0.44765625, 0.1662037037037)
        elif round == 13:
            sniper2 = Monkey("sniper", 0.49765625, 0.9736111111111)
        elif round == 25:
            village = Monkey("village", 0.44765625, 0.9513888888889)
            village.upgrade(["0-0-1", "0-0-2"])
            sniper1.upgrade(["1-0-0", "1-1-0"])
        elif round == 26:
            sniper1.upgrade(["1-2-0"])
        elif round == 31:
            sniper1.upgrade(["1-3-0"])
            sniper1.target("first")
        elif round == 34:
            sniper2.upgrade(["0-1-0", "0-2-0", "0-2-1", "0-2-2"])
        elif round == 37:
            sniper2.upgrade(["0-2-3"])
        elif round == 40:
            sniper2.upgrade(["0-2-4"])
        elif round == 42:
            alch = Monkey("alch", 0.4924479166667, 0.9180555555556)
            village.upgrade(["1-0-2", "2-0-2"])
        elif round == 45:
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
        elif round == 51:
            sniper2.upgrade(["0-2-5"])
            glue = Monkey("glue", 0.43828125, 0.1087962962963)
            glue.target("strong")
        elif round == 54:
            glue.upgrade(["0-1-0", "0-1-1", "0-1-2", "0-1-3"])
        elif round == 55:
            engi = Monkey("engineer", 0.4403645833333, 0.0421296296296)
            engi.upgrade(["0-1-0", "0-2-0", "0-3-0"])
            engi.special(1, 0.43828125, 0.2217592592593)
        elif round == 56:
            alch.upgrade(["4-2-0"])
        elif round == 81:
            alch.upgrade(["5-2-0"])
        elif round == 82:
            glue.upgrade(["0-2-3"])
        elif round == 84:
            sniper1.upgrade(["1-4-0"])
        elif round == 88:
            sniper1.upgrade(["1-5-0"])
        elif round == 89:
            sniper1.upgrade(["2-5-0"])
            sniper3 = Monkey("sniper", 0.4018229166667, 0.9717592592593)
        elif round == 91:
            sniper3.upgrade(["0-1-0", "0-2-0", "0-2-1", "0-2-2", "0-2-3"])
        elif round == 92:
            sniper3.upgrade(["0-2-4"])
            sniper4 = Monkey("sniper", 0.40703125, 0.9069444444444)
        elif round == 94:
            sniper4.upgrade(["0-1-0", "0-2-0", "0-2-1", "0-2-2", "0-2-3", "0-2-4"])
            sniper5 = Monkey("sniper", 0.40078125, 0.8513888888889)
        elif round == 96:
            sniper5.upgrade(["0-1-0", "0-2-0", "0-2-1", "0-2-2", "0-2-3", "0-2-4"])
            sniper6 = Monkey("sniper", 0.4393229166667, 0.875462962963)
            sniper7 = Monkey("sniper", 0.4361979166667, 0.8125)
        elif round == 98:
            sniper6.upgrade(["0-1-0", "0-2-0", "0-2-1", "0-2-2", "0-2-3", "0-2-4"])
            sniper7.upgrade(["0-1-0", "0-2-0", "0-2-1", "0-2-2", "0-2-3", "0-2-4"])
