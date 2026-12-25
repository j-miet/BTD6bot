"""
[Resolution] -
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
            dart1 = Monkey("dart", 0.2268229166667, 0.5060185185185)
            dart2 = Monkey("dart", 0.6502604166667, 0.5300925925926)
            dart3 = Monkey("dart", 0.41484375, 0.2726851851852)
        elif round == 4:
            sniper = Monkey("sniper", 0.2450520833333, 0.2726851851852)
            sniper.target("strong")
        elif round == 6:
            Hero(0.46484375, 0.2875)
        elif round == 9:
            sniper2 = Monkey("sniper", 0.6325520833333, 0.2578703703704)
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
