"""
[Resolution] 1920x1080
[Hero] -
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
sniper 0-2-4
heli 3-0-2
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
            sniper1 = Monkey("sniper", 0.6236979166667, 0.7365740740741)
            sniper2 = Monkey("sniper", 0.6486979166667, 0.7828703703704)
        elif round == 3:
            sniper2.target("strong")
        elif round == 4:
            sniper3 = Monkey("sniper", 0.6080729166667, 0.7902777777778)
        elif round == 10:
            heli = Monkey("heli", 0.8153645833333, 0.5125)
            heli.special(1, 0.44140625, 0.5532407407407)
        elif round == 13:
            heli.upgrade(["1-0-0"])
        elif round == 15:
            heli.upgrade(["2-0-0"])
        elif round == 21:
            heli.upgrade(["3-0-0"])
        elif round == 22:
            sniper1.upgrade(["0-1-0"])
        elif round == 25:
            heli.upgrade(["3-0-1", "3-0-2"])
        elif round == 28:
            sniper1.upgrade(["0-2-0", "0-2-1", "0-2-2"])
        elif round == 33:
            sniper1.upgrade(["0-2-3"])
        elif round == 34:
            alch = Monkey("alch", 0.83203125, 0.4282407407407)
        elif round == 36:
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 39:
            sniper1.upgrade(["0-2-4"])
