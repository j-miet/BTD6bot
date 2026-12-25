"""
[Resolution] 1920x1080
[Hero] Sauda
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
ace 2-0-5

alch 3-2-0
druid 1-3-0

village 2-2-2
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
            hero = Hero(0.43359375, 0.5171296296296)
        elif round == 14:
            druid = Monkey("druid", 0.5122395833333, 0.5097222222222)
        elif round == 16:
            druid.upgrade(["0-1-0", "0-2-0", "0-3-0"])
        elif round == 18:
            druid.upgrade(["1-3-0"])
        elif round == 30:
            village1 = Monkey("village", 0.81640625, 0.6800925925926)
            village1.upgrade(["0-0-1", "0-0-2"])
        elif round == 35:
            ace = Monkey("ace", 0.7591145833333, 0.7615740740741)
            ace.upgrade(["0-0-1", "0-0-2", "0-0-3"])
        elif round == 36:
            ace.upgrade(["1-0-3", "2-0-3"])
        elif round == 38:
            alch = Monkey("alch", 0.8278645833333, 0.7652777777778)
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
        elif round == 41:
            village2 = Monkey("village", 0.8080729166667, 0.8467592592593)
            village2.upgrade(["0-1-0", "0-2-0"])
        elif round == 43:
            village2.upgrade(["1-2-0", "2-2-0"])
        elif round == 55:
            ace.upgrade(["2-0-4"])
        elif round == 63:
            ice = Monkey("ice", 0.36796875, 0.5041666666667)
            ice.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-1-0"])
        elif round == 90:
            ability(2, 4)
        elif round == 93:
            ability(2, 4.5)
            ace.upgrade(["2-0-5"])
