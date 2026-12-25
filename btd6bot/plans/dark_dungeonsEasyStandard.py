"""
[Resolution] -
[Hero] Sauda
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 1-3-0
tack 2-0-4

alch 3-0-0
druid 1-3-0

spike 0-0-2
engineer 1-0-0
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
            dart1 = Monkey("dart", 0.1466145833333, 0.7356481481481)
            dart2 = Monkey("dart", 0.4080729166667, 0.8856481481481)
            dart3 = Monkey("dart", 0.8236979166667, 0.9199074074074)
        elif round == 3:
            dart4 = Monkey("dart", 0.8247395833333, 0.4337962962963)
            dart3.target("strong")
        elif round == 4:
            dart1.upgrade(["0-1-0"])
            dart2.upgrade(["0-1-0"])
        elif round == 5:
            dart5 = Monkey("dart", 0.4830729166667, 0.9597222222222)
        elif round == 6:
            engi1 = Monkey("engineer", 0.10078125, 0.7347222222222)
        elif round == 9:
            Hero(0.75078125, 0.3143518518519)
            dart4.target("strong")
        elif round == 10:
            dart2.target("strong")
            dart2.upgrade(["0-2-0"])
        elif round == 11:
            dart2.upgrade(["0-3-0"])
        elif round == 13:
            engi1.upgrade(["1-0-0"])
        elif round == 15:
            dart4.upgrade(["1-0-0"])
        elif round == 18:
            spike1 = Monkey("spike", 0.07890625, 0.2328703703704)
        elif round == 21:
            spike2 = Monkey("spike", 0.5143229166667, 0.4791666666667)
        elif round == 25:
            tack1 = Monkey("tack", 0.4830729166667, 0.8912037037037)
            tack1.upgrade(["0-0-1", "0-0-2"])
        elif round == 26:
            tack1.upgrade(["0-0-3", "1-0-3", "2-0-3"])
        elif round == 27:
            alch1 = Monkey("alch", 0.5653645833333, 0.8513888888889)
            alch1.target("strong")
            druid = Monkey("druid", 0.1684895833333, 0.8634259259259)
            druid.upgrade(["1-0-0"])
        elif round == 30:
            druid.upgrade(["1-1-0", "1-2-0"])
        elif round == 31:
            druid.upgrade(["1-3-0"])
        elif round == 32:
            spike1.upgrade(["0-0-1", "0-0-2"])
            spike1.target("close")
        elif round == 33:
            spike2.upgrade(["0-0-1", "0-0-2"])
        elif round == 35:
            alch1.upgrade(["1-0-0"])
        elif round == 37:
            druid.target("strong")
            dart4.upgrade(["2-0-0", "3-0-0", "3-1-0", "3-2-0"])
            tack1.upgrade(["2-0-4"])
        elif round == 39:
            alch1.upgrade(["2-0-0", "3-0-0"])
