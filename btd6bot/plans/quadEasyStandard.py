"""
[Resolution] 1920x1080
[Hero] Sauda
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0

sniper 1-2-4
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
            dart1 = Monkey("dart", 0.2091145833333, 0.5189814814815)
            dart2 = Monkey("dart", 0.66796875, 0.5263888888889)
            dart3 = Monkey("dart", 0.4075520833333, 0.2375)
        elif round == 4:
            sniper = Monkey("sniper", 0.2846354166667, 0.2717592592593)
            sniper.target("strong")
        elif round == 6:
            Hero(0.46171875, 0.2356481481481)
        elif round == 9:
            sniper2 = Monkey("sniper", 0.23828125, 0.3171296296296)
        elif round == 11:
            sniper2.upgrade(["0-0-1", "0-0-2"])
        elif round == 14:
            sniper2.upgrade(["0-1-2", "0-2-2"])
        elif round == 21:
            sniper.upgrade(["0-0-1", "0-0-2"])
        elif round == 25:
            sniper2.upgrade(["0-2-3"])
        elif round == 27:
            sniper.upgrade(["1-0-2"])
        elif round == 34:
            sniper2.upgrade(["0-2-4"])
        elif round == 36:
            sniper.upgrade(["1-0-3"])
        elif round == 39:
            sniper.upgrade(["2-0-3"])
