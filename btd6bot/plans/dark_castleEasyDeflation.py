"""
[Resolution] 1920x1080
[Hero] Gwen
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
ace 2-0-3

alch 4-2-0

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
            Hero(0.29765625, 0.4439814814815)
            village = Monkey("village", 0.36328125, 0.3615740740741)
            village.upgrade(["1-0-0", "2-0-0", "2-1-0", "2-2-0"])
            ace1 = Monkey("ace", 0.3830729166667, 0.1976851851852)
            ace1.upgrade(["1-0-0", "2-0-0", "2-0-1", "2-0-2", "2-0-3"])
            forward()
            ninja = Monkey("ninja", 0.3966145833333, 0.4152777777778)
            ninja.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-0-1", "4-0-2"])
            alch = Monkey("alch", 0.42578125, 0.2717592592593)
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-0-1"])
