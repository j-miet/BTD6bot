"""
[Resolution] 1920x1080
[Hero] Sauda
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 1-3-1

druid 1-3-0

sniper 0-2-4

spike 0-0-2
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
            dart1 = Monkey("dart", 0.14765625, 0.6189814814815)
            dart2 = Monkey("dart", 0.44140625, 0.900462962963)
            dart3 = Monkey("dart", 0.3518229166667, 0.7560185185185)
        elif round == 3:
            dart4 = Monkey("dart", 0.1174479166667, 0.450462962963)
            dart4.upgrade(["0-1-0"])
            dart2.upgrade(["1-0-0", "1-1-0"])
        elif round == 4:
            dart3.upgrade(["0-0-1"])
        elif round == 7:
            Hero(0.38828125, 0.7560185185185)
        elif round == 10:
            dart1.upgrade(["0-1-0", "0-2-0", "0-3-0"])
        elif round == 13:
            druid = Monkey("druid", 0.40390625, 0.1449074074074)
            druid.upgrade(["0-1-0"])
        elif round == 15:
            dart3.upgrade(["0-1-1", "0-2-1", "0-3-1"])
        elif round == 19:
            druid.upgrade(["0-2-0", "0-3-0"])
        elif round == 21:
            druid.upgrade(["1-3-0"])
        elif round == 27:
            druid.target("strong")
            spike1 = Monkey("spike", 0.0966145833333, 0.7949074074074)
        elif round == 28:
            spike1.upgrade(["0-0-1", "0-0-2"])
            spike1.target("close")
        elif round == 30:
            spike2 = Monkey("spike", 0.3080729166667, 0.7597222222222)
            spike2.upgrade(["0-0-1", "0-0-2"])
        elif round == 31:
            spike2.target("smart")
            sniper = Monkey("sniper", 0.50390625, 0.1060185185185)
        elif round == 33:
            sniper.upgrade(["0-1-0", "0-2-0"])
        elif round == 35:
            sniper.upgrade(["0-2-1", "0-2-2"])
        elif round == 36:
            sniper.upgrade(["0-2-3"])
        elif round == 38:
            sniper.upgrade(["0-2-4"])
