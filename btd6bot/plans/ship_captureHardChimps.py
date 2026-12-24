"""
[Resolution] 1920x1080
[Hero] Striker
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-2-4
glue 0-2-5

boat 3-2-0

alch 4-2-0
druid 0-0-0

spike 2-4-5
village 2-3-0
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
            druid = Monkey("druid", 0.43515625, 0.8449074074074)
            dart = Monkey("dart", 0.39765625, 0.8402777777778)
        elif round == 8:
            druid.upgrade(["0-1-0"])
        elif round == 9:
            dart2 = Monkey("dart", 0.4716145833333, 0.8421296296296)
        elif round == 10:
            dart2.upgrade(["0-0-1", "0-0-2"])
        elif round == 13:
            dart2.upgrade(["0-0-3"])
        elif round == 14:
            dart2.upgrade(["0-1-3", "0-2-3"])
        elif round == 17:
            hero = Hero(0.4330729166667, 0.7763888888889)
        elif round == 26:
            dart2.upgrade(["0-2-4"])
        elif round == 29:
            click(0.4325520833333, 0.5958333333333)
            wait(1)
            click(0.4700520833333, 0.5773148148148)
        elif round == 30:
            boat = Monkey("boat", 0.48671875, 0.675462962963)
        elif round == 31:
            boat.upgrade(["0-1-0"])
        elif round == 32:
            boat.upgrade(["0-2-0"])
        elif round == 33:
            boat.upgrade(["1-2-0", "2-2-0"])
        elif round == 37:
            boat.upgrade(["3-2-0"])
        elif round == 38:
            alch = Monkey("alch", 0.5763020833333, 0.649537037037)
            alch.upgrade(["1-0-0", "2-0-0"])
        elif round == 39:
            alch.upgrade(["3-0-0", "3-1-0", "3-2-0"])
        elif round == 41:
            village = Monkey("village", 0.51953125, 0.8587962962963)
        elif round == 43:
            village.upgrade(["1-0-0", "2-0-0", "2-1-0"])
        elif round == 44:
            village.upgrade(["2-2-0"])
        elif round == 49:
            boat.upgrade(["4-2-0"])
        elif round == 51:
            spike = Monkey("spike", 0.4549479166667, 0.9050925925926)
            spike.upgrade(["1-0-0", "2-0-0", "2-0-1", "2-0-2"])
            spike.target("smart")
        elif round == 52:
            spike.upgrade(["2-0-3", "2-0-4"])
        elif round == 70:
            boat.upgrade(["5-2-0"])
            alch.upgrade(["4-2-0"])
        elif round == 82:
            spike.upgrade(["2-0-5"])
            alch2 = Monkey("alch", 0.49453125, 0.9273148148148)
        elif round == 83:
            alch2.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-1-0", "4-2-0"])
        elif round == 85:
            glue = Monkey("glue", 0.4393229166667, 0.5875)
            glue.upgrade(["0-1-0", "0-2-0", "0-2-1", "0-2-2", "0-2-3", "0-2-4"])
        elif round == 95:
            glue.upgrade(["0-2-5"])
        elif round == 96:
            alch3 = Monkey("alch", 0.48515625, 0.5365740740741)
            alch3.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-1-0", "4-2-0"])
        elif round == 97:
            spike2 = Monkey("spike", 0.53828125, 0.2856481481481)
            spike2.upgrade(["1-0-0", "1-1-0", "1-2-0", "1-3-0"])
        elif round == 98:
            spike2.upgrade(["1-4-0"])
            spike3 = Monkey("spike", 0.4872395833333, 0.2976851851852)
            spike3.upgrade(["1-0-0", "1-1-0", "1-2-0", "1-3-0"])
        elif round == 100:
            ability(4, 3)
