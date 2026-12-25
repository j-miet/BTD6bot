"""
[Resolution] -
[Hero] -
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
sniper 2-2-4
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
            sniper1 = Monkey("sniper", 0.6278645833333, 0.7699074074074)
            sniper2 = Monkey("sniper", 0.4372395833333, 0.6847222222222)
        elif round == 3:
            sniper2.target("strong")
        elif round == 4:
            sniper3 = Monkey("sniper", 0.4372395833333, 0.3050925925926)
        elif round == 8:
            sniper1.upgrade(["0-0-1", "0-0-2"])
        elif round == 11:
            sniper1.upgrade(["0-1-2", "0-2-2"])
        elif round == 21:
            sniper1.upgrade(["0-2-3"])
        elif round == 25:
            sniper2.upgrade(["1-0-0", "1-0-1", "1-0-2"])
        elif round == 33:
            sniper1.upgrade(["0-2-4"])
        elif round == 36:
            sniper2.upgrade(["1-0-3"])
        elif round == 37:
            sniper2.upgrade(["2-0-3"])
