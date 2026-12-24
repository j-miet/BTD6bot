"""
[Resolution] 1920x1080
[Hero] Gwen
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-2

sub 3-0-1
boat 5-2-0
ace 5-0-2

alch 4-0-1
druid 2-5-0
mermonkey 4-0-2

village 2-2-0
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
            dart1 = Monkey("dart", 0.36484375, 0.8115740740741)
            sub = Monkey("sub", 0.43515625, 0.4217592592593)
        elif round == 7:
            dart2 = Monkey("dart", 0.50234375, 0.8134259259259)
        elif round == 9:
            sub.upgrade(["0-0-1"])
        elif round == 13:
            hero = Hero(0.3705729166667, 0.6402777777778)
        elif round == 15:
            boat = Monkey("boat", 0.4018229166667, 0.5958333333333)
            hero.special(1, 0.32734375, 0.5162037037037)
            ability(1, 3.5)
        elif round == 17:
            boat.upgrade(["0-1-0"])
        elif round == 19:
            boat.upgrade(["0-2-0"])
            ability(1, 2.5)
        elif round == 20:
            boat.upgrade(["1-2-0"])
        elif round == 22:
            boat.upgrade(["2-2-0"])
            desperado = Monkey("desperado", 0.49140625, 0.3837962962963)
        elif round == 23:
            ability(1, 2)
        elif round == 25:
            sub.upgrade(["1-0-1", "2-0-1"])
        elif round == 27:
            ability(1, 9)
        elif round == 31:
            ability(1, 1.5)
        elif round == 33:
            sub.upgrade(["3-0-1"])
        elif round == 34:
            ability(1, 1.5)
            sub.special(1)
            boat.upgrade(["3-2-0"])
        elif round == 35:
            sub.special(1)
        elif round == 36:
            click(0.4434895833333, 0.7680555555556)
            click(0.49453125, 0.825462962963)
        elif round == 37:
            ace = Monkey("ace", 0.4434895833333, 0.749537037037)
            ace.upgrade(["1-0-0", "2-0-0"])
        elif round == 38:
            ace.upgrade(["3-0-0"])
        elif round == 39:
            alch = Monkey("alch", 0.40078125, 0.6717592592593)
            alch.upgrade(["1-0-0", "2-0-0"])
            sub.special(1)
        elif round == 40:
            ability(1)
        elif round == 41:
            sub.special(1)
            alch.upgrade(["3-0-0"])
        elif round == 42:
            village = Monkey("village", 0.49453125, 0.6625)
            village.upgrade(["1-0-0"])
        elif round == 43:
            ability(1, 2.5)
            village.upgrade(["2-0-0"])
        elif round == 44:
            ace.upgrade(["3-0-1", "3-0-2"])
        elif round == 45:
            village.upgrade(["2-1-0", "2-2-0"])
            sub.special(1)
        elif round == 49:
            ability(1, 2)
            boat.upgrade(["4-2-0"])
        elif round == 63:
            ability(1, 2)
            ability(2, 7)
            ability(1, 13)
        elif round == 64:
            boat.upgrade(["5-2-0"])
        elif round == 66:
            alch.upgrade(["4-0-0", "4-0-1"])
        elif round == 69:
            ace.upgrade(["4-0-2"])
        elif round == 84:
            ace.upgrade(["5-0-2"])
            mermonkey = Monkey("mermonkey", 0.4455729166667, 0.6217592592593)
            mermonkey.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 85:
            mermonkey.upgrade(["4-0-0", "4-0-1", "4-0-2"])
        elif round == 87:
            druid = Monkey("druid", 0.3559895833333, 0.5050925925926)
            druid.upgrade(["1-0-0", "2-0-0", "2-1-0", "2-2-0", "2-3-0"])
        elif round == 89:
            druid.upgrade(["2-4-0"])
        elif round == 98:
            druid.upgrade(["2-5-0"])
        elif round == 99:
            ability(2, 2)
        elif round == 100:
            ability(1, 3)
            ability(2)
