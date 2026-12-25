"""
[Resolution] -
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
            hero = Hero(0.5138020833333, 0.4393518518519)
        elif round == 2:
            dart1 = Monkey("dart", 0.0908854166667, 0.5976851851852)
        elif round == 3:
            dart2 = Monkey("dart", 0.3111979166667, 0.4467592592593)
        elif round == 4:
            dart3 = Monkey("dart", 0.3611979166667, 0.4560185185185)
        elif round == 9:
            spike = Monkey("spike", 0.8190104166667, 0.6023148148148)
        elif round == 11:
            druid = Monkey("druid", 0.5044270833333, 0.6023148148148)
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
            alch = Monkey("alch", 0.7122395833333, 0.6800925925926)
        elif round == 35:
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 38:
            spike2 = Monkey("spike", 0.7622395833333, 0.6467592592593)
            spike2.upgrade(["1-0-0", "2-0-0", "2-0-1", "2-0-2"])
        elif round == 39:
            spike2.upgrade(["3-0-2"])
            spike2.target("close")
            alch.upgrade(["3-0-1"])
