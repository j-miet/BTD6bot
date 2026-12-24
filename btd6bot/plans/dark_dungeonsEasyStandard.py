"""
[Resolution] 1920x1080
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
            dart1 = Monkey("dart", 0.15078125, 0.7578703703704)
            dart2 = Monkey("dart", 0.4153645833333, 0.8800925925926)
            dart3 = Monkey("dart", 0.69453125, 0.9736111111111)
        elif round == 3:
            dart4 = Monkey("dart", 0.8059895833333, 0.4763888888889)
            dart3.target("strong")
        elif round == 4:
            dart1.upgrade(["0-1-0"])
            dart2.upgrade(["0-1-0"])
        elif round == 5:
            dart5 = Monkey("dart", 0.4153645833333, 0.8273148148148)
        elif round == 6:
            engi1 = Monkey("engineer", 0.11328125, 0.7439814814815)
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
            spike1 = Monkey("spike", 0.0955729166667, 0.2625)
        elif round == 21:
            spike2 = Monkey("spike", 0.5268229166667, 0.4347222222222)
        elif round == 25:
            tack1 = Monkey("tack", 0.46953125, 0.8717592592593)
            tack1.upgrade(["0-0-1", "0-0-2"])
        elif round == 26:
            tack1.upgrade(["0-0-3", "1-0-3", "2-0-3"])
        elif round == 27:
            alch1 = Monkey("alch", 0.5497395833333, 0.8236111111111)
            alch1.target("strong")
            druid = Monkey("druid", 0.17578125, 0.8467592592593)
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
