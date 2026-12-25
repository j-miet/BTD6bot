"""
[Resolution] 1920x1080
[Hero] -
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
druid 1-3-0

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
            sniper1 = Monkey("sniper", 0.6153645833333, 0.7800925925926)
            sniper2 = Monkey("sniper", 0.65078125, 0.7930555555556)
            sniper2.target("strong")
        elif round == 3:
            sniper3 = Monkey("sniper", 0.1330729166667, 0.8939814814815)
        elif round == 6:
            druid = Monkey("druid", 0.2330729166667, 0.4421296296296)
        elif round == 10:
            druid.upgrade(["0-1-0"], cpos=(0.1309895833333, 0.2884259259259))
        elif round == 12:
            druid.upgrade(["0-2-0", "0-3-0"], cpos=(0.1361979166667, 0.299537037037))
        elif round == 13:
            druid.upgrade(["1-3-0"], cpos=(0.1622395833333, 0.3847222222222))
            druid.target("strong")
        elif round == 16:
            sniper1.upgrade(["0-1-0", "0-2-0"], cpos=(0.7236979166667, 0.8199074074074))
        elif round == 19:
            sniper1.upgrade(["0-2-1", "0-2-2"], cpos=(0.65703125, 0.7828703703704))
        elif round == 27:
            sniper1.upgrade(["0-2-3"], cpos=(0.7622395833333, 0.8513888888889))
        elif round == 34:
            sniper1.upgrade(["0-2-4"], cpos=(0.7205729166667, 0.825462962963))
        elif round == 38:
            sniper2.upgrade(["1-0-0", "1-0-1", "1-0-2", "1-0-3"], cpos=(0.7622395833333, 0.8606481481481))
        elif round == 39:
            sniper2.upgrade(["2-0-3"], cpos=(0.8028645833333, 0.8958333333333))
