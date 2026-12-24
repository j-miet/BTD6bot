"""
[Resolution] 1920x1080
[Hero] Sauda
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0
tack 2-0-4

alch 3-0-1
druid 2-3-0

spike 3-0-2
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
            hero = Hero(0.5294270833333, 0.4578703703704)
        elif round == 2:
            dart1 = Monkey("dart", 0.1158854166667, 0.5791666666667)
        elif round == 3:
            dart2 = Monkey("dart", 0.3143229166667, 0.4652777777778)
        elif round == 4:
            dart3 = Monkey("dart", 0.3486979166667, 0.4652777777778)
        elif round == 9:
            spike = Monkey("spike", 0.8315104166667, 0.6615740740741)
        elif round == 11:
            druid = Monkey("druid", 0.49140625, 0.5800925925926)
        elif round == 13:
            druid.upgrade(["0-1-0", "0-2-0"])
        elif round == 16:
            druid.upgrade(["0-3-0"])
        elif round == 20:
            druid.upgrade(["1-3-0", "2-3-0"])
        elif round == 22:
            spike.upgrade(["0-0-1", "0-0-2"])
            spike.target("close")
        elif round == 26:
            spike.upgrade(["1-0-2", "2-0-2"])
        elif round == 31:
            spike.upgrade(["3-0-2"])
        elif round == 33:
            alch = Monkey("alch", 0.7815104166667, 0.6050925925926)
        elif round == 35:
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 38:
            spike2 = Monkey("spike", 0.8309895833333, 0.5875)
            spike2.upgrade(["1-0-0", "2-0-0", "2-0-1", "2-0-2"])
        elif round == 39:
            spike2.upgrade(["3-0-2"])
            spike2.target("close")
            alch.upgrade(["3-0-1"])
