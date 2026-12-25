"""
[Resolution] -
[Hero] Sauda
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
sub 2-0-4

ninja 4-0-2
alch 3-0-0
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
            dart = Monkey("dart", 0.51484375, 0.6375)
            dart.upgrade(["0-1-0", "0-2-0"])
        elif round == 3:
            dart.upgrade(["0-3-0", "0-3-1"])
        elif round == 6:
            hero = Hero(0.28046875, 0.4337962962963)
        elif round == 8:
            ninja = Monkey("ninja", 0.2809895833333, 0.5949074074074)
        elif round == 10:
            ninja.upgrade(["1-0-0"])
        elif round == 12:
            ninja.upgrade(["2-0-0", "2-0-1"])
        elif round == 15:
            ninja.upgrade(["3-0-1"])
        elif round == 18:
            sub = Monkey("sub", 0.58203125, 0.3708333333333)
            sub.upgrade(["1-0-0", "2-0-0"])
        elif round == 21:
            sub.upgrade(["2-0-1"])
        elif round == 23:
            sub.upgrade(["2-0-2"])
        elif round == 27:
            sub.upgrade(["2-0-3"])
            alch = Monkey("alch", 0.47421875, 0.3837962962963)
            alch.target("strong")
        elif round == 33:
            sub.upgrade(["2-0-4"])
        elif round == 34:
            alch.upgrade(["1-0-0", "2-0-0"])
        elif round == 35:
            alch.upgrade(["3-0-0"])
        elif round == 37:
            ninja.upgrade(["4-0-1", "4-0-2"])
            alch2 = Monkey("alch", 0.26015625, 0.6847222222222)
        elif round == 39:
            alch2.upgrade(["1-0-0", "2-0-0", "3-0-0"])
