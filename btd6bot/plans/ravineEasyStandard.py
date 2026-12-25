"""
[Resolution] -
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
            dart1 = Monkey("dart", 0.1528645833333, 0.6393518518519)
            dart2 = Monkey("dart", 0.4330729166667, 0.9189814814815)
            dart3 = Monkey("dart", 0.33828125, 0.7671296296296)
        elif round == 3:
            dart4 = Monkey("dart", 0.0934895833333, 0.4449074074074)
            dart4.upgrade(["0-1-0"])
            dart2.upgrade(["1-0-0", "1-1-0"])
        elif round == 4:
            dart3.upgrade(["0-0-1"])
        elif round == 7:
            Hero(0.3747395833333, 0.7541666666667)
        elif round == 10:
            dart1.upgrade(["0-1-0", "0-2-0", "0-3-0"])
        elif round == 13:
            druid = Monkey("druid", 0.3966145833333, 0.1875)
            druid.upgrade(["0-1-0"])
        elif round == 15:
            dart3.upgrade(["0-1-1", "0-2-1", "0-3-1"])
        elif round == 19:
            druid.upgrade(["0-2-0", "0-3-0"])
        elif round == 21:
            druid.upgrade(["1-3-0"])
        elif round == 27:
            druid.target("strong")
            spike1 = Monkey("spike", 0.1049479166667, 0.8189814814815)
        elif round == 28:
            spike1.upgrade(["0-0-1", "0-0-2"])
            spike1.target("close")
        elif round == 30:
            spike2 = Monkey("spike", 0.28828125, 0.774537037037)
            spike2.upgrade(["0-0-1", "0-0-2"])
        elif round == 31:
            spike2.target("smart")
            sniper = Monkey("sniper", 0.6080729166667, 0.1226851851852)
        elif round == 33:
            sniper.upgrade(["0-1-0", "0-2-0"])
        elif round == 35:
            sniper.upgrade(["0-2-1", "0-2-2"])
        elif round == 36:
            sniper.upgrade(["0-2-3"])
        elif round == 38:
            sniper.upgrade(["0-2-4"])
