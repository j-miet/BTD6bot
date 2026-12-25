"""
[Resolution] 1920x1080
[Hero] Rosalia
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0

sub 1-0-1
sniper 1-2-2
ace 2-0-5

alch 3-2-0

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
            sub = Monkey("sub", 0.21328125, 0.5652777777778)
            dart = Monkey("dart", 0.3372395833333, 0.4523148148148)
        elif round == 8:
            sub.upgrade(["1-0-0"])
        elif round == 9:
            sub.upgrade(["1-0-1"])
        elif round == 13:
            hero = Hero(0.68203125, 0.3226851851852)
            hero.special(2, 0.68203125, 0.2726851851852)
        elif round == 15:
            sniper = Monkey("sniper", 0.3184895833333, 0.5263888888889)
        elif round == 18:
            sniper.upgrade(["0-1-0", "0-2-0"])
        elif round == 21:
            sniper.upgrade(["0-2-1", "0-2-2"])
        elif round == 22:
            ability(1, 3)
        elif round == 26:
            sniper2 = Monkey("sniper", 0.2184895833333, 0.4652777777778)
            sniper2.upgrade(["1-0-0"])
            sniper2.target("strong")
        elif round == 30:
            click(0.5830729166667, 0.5134259259259)
            wait(0.25)
            click(0.6361979166667, 0.5856481481481)
        elif round == 32:
            ace = Monkey("ace", 0.5497395833333, 0.4782407407407)
            ace.upgrade(["0-0-1", "0-0-2"])
        elif round == 35:
            ace.upgrade(["0-0-3"])
            ace.center(0.75078125, 0.8782407407407)
        elif round == 37:
            ace.upgrade(["1-0-3", "2-0-3"])
        elif round == 38:
            ability(1, 5)
        elif round == 39:
            alch = Monkey("alch", 0.57890625, 0.5634259259259)
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
        elif round == 40:
            ability(2)
            ability(1)
        elif round == 42:
            village = Monkey("village", 0.62265625, 0.5097222222222)
            village.upgrade(["0-1-0", "0-2-0"])
        elif round == 44:
            village.upgrade(["1-2-0", "2-2-0"])
        elif round == 55:
            ace.upgrade(["2-0-4"])
        elif round == 88:
            ace.upgrade(["2-0-5"])
