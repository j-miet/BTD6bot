"""
[Resolution] 1920x1080
[Hero] Obyn
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0

sniper 2-2-5

super 3-2-2
ninja 2-2-0
alch 5-2-0

village 2-0-2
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
            dart = Monkey("dart", 0.3403645833333, 0.5041666666667)
            desp = Monkey("desperado", 0.43203125, 0.674537037037)
            desp.target("strong")
        elif round == 8:
            sniper1 = Monkey("sniper", 0.48828125, 0.4412037037037)
            sniper1.target("strong")
        elif round == 9:
            desp.target("first")
        elif round == 10:
            sniper2 = Monkey("sniper", 0.47265625, 0.3152777777778)
            sniper2.target("strong")
        elif round == 13:
            hero = Hero(0.5153645833333, 0.4837962962963)
        elif round == 14:
            druid1 = Monkey("druid", 0.5372395833333, 0.3597222222222)
        elif round == 15:
            druid1.upgrade(["0-1-0"])
        elif round == 16:
            druid1.upgrade(["0-2-0"])
        elif round == 19:
            sniper2.target("first")
            ability(1, 2.25)
        elif round == 20:
            sniper2.target("strong")
        elif round == 21:
            druid1.upgrade(["0-3-0"])
        elif round == 23:
            sniper1.upgrade(["0-0-1"])
        elif round == 24:
            sniper1.upgrade(["0-1-1"])
        elif round == 25:
            sniper1.upgrade(["0-1-2"])
        elif round == 27:
            sniper1.upgrade(["0-2-2"])
            sniper1.target("first")
            druid1.upgrade(["1-3-0"])
        elif round == 30:
            druid1.upgrade(["2-3-0"])
        elif round == 35:
            sniper1.upgrade(["0-2-3"])
        elif round == 39:
            sniper1.upgrade(["0-2-4"])
        elif round == 47:
            village1 = Monkey("village", 0.4403645833333, 0.424537037037)
            village1.upgrade(["0-0-1", "0-0-2", "1-0-2", "2-0-2"])
        elif round == 48:
            alch1 = Monkey("alch", 0.4684895833333, 0.4856481481481)
            alch1.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-1-0", "4-2-0"])
        elif round == 54:
            sniper1.upgrade(["0-2-5"])
        elif round == 55:
            super1 = Monkey("super", 0.4424479166667, 0.5523148148148)
        elif round == 57:
            super1.upgrade(["1-0-0", "2-0-0"])
        elif round == 68:
            super1.upgrade(["3-0-0"])
        elif round == 71:
            super1.upgrade(["3-0-1", "3-0-2"])
        elif round == 86:
            alch1.upgrade(["5-2-0"])
            ninja1 = Monkey("ninja", 0.4903645833333, 0.5449074074074)
        elif round == 87:
            ninja1.upgrade(["0-1-0", "0-2-0", "1-2-0", "2-2-0"])
            ninja1.special(1)
            ninja1.target("strong")
        elif round == 88:
            super2 = Monkey("super", 0.39140625, 0.4949074074074)
        elif round == 89:
            super2.upgrade(["1-0-0", "2-0-0"])
        elif round == 94:
            super2.upgrade(["3-0-0"])
        elif round == 95:
            super2.upgrade(["3-1-0", "3-2-0"])
        elif round == 97:
            sniper2.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "1-0-4", "2-0-4"])
        elif round == 98:
            sniper3 = Monkey("sniper", 0.3872395833333, 0.4208333333333)
            sniper3.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "1-0-4", "2-0-4"])
