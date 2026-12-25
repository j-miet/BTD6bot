"""
[Resolution] -
[Hero] -
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
desperado 0-0-0

sniper 2-2-4

wizard 3-0-2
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
            desp1 = Monkey("desperado", 0.3403645833333, 0.4680555555556)
            desp2 = Monkey("desperado", 0.4434895833333, 0.6347222222222)
            desp2.target("strong")
        elif round == 2:
            desp3 = Monkey("desperado", 0.4247395833333, 0.3643518518519)
            desp3.target("strong")
        elif round == 4:
            wizard = Monkey("wizard", 0.48515625, 0.5439814814815)
            wizard.target("strong")
        elif round == 6:
            sniper1 = Monkey("sniper", 0.2236979166667, 0.8847222222222)
            sniper1.target("strong")
        elif round == 8:
            sniper2 = Monkey("sniper", 0.29765625, 0.7921296296296)
            sniper2.upgrade(["0-1-0"])
        elif round == 10:
            sniper2.upgrade(["0-1-1"])
        elif round == 14:
            sniper2.upgrade(["0-1-2", "0-2-2"])
        elif round == 16:
            sniper1.upgrade(["0-0-1", "0-0-2"])
        elif round == 18:
            sniper1.upgrade(["1-0-2"])
        elif round == 21:
            wizard.upgrade(["1-0-0", "1-0-1", "2-0-1"])
            wizard.target("first")
        elif round == 27:
            wizard.upgrade(["3-0-1", "3-0-2"])
        elif round == 32:
            sniper2.upgrade(["0-2-3"])
        elif round == 36:
            sniper2.upgrade(["0-2-4"])
        elif round == 39:
            sniper1.upgrade(["1-0-3", "2-0-3"])
