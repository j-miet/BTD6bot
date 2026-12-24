"""
[Resolution] 1920x1080
[Hero] Rosalia
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0

sniper 0-2-2
ace 2-0-5

alch 3-2-0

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
            dart1 = Monkey("dart", 0.78671875, 0.2356481481481)
            dart2 = Monkey("dart", 0.0950520833333, 0.2467592592593)
        elif round == 7:
            sniper = Monkey("sniper", 0.7872395833333, 0.3078703703704)
        elif round == 11:
            hero = Hero(0.5153645833333, 0.5541666666667)
            hero.special(2, 0.5997395833333, 0.5319444444444)
        elif round == 15:
            ability(1, 6)
        elif round == 16:
            click(0.4278645833333, 0.4819444444444)
            wait(0.25)
            click(0.48203125, 0.5856481481481)
            wait(0.5)
            hero.special(2, 0.42890625, 0.4152777777778)
        elif round == 19:
            sniper.upgrade(["0-0-1", "0-0-2"])
        elif round == 21:
            ability(1, 1)
        elif round == 22:
            sniper.upgrade(["0-1-2", "0-2-2"])
        elif round == 27:
            hero.special(1)
        elif round == 33:
            village1 = Monkey("village", 0.4924479166667, 0.6893518518519)
            village1.upgrade(["0-0-1", "0-0-2"])
        elif round == 34:
            ace = Monkey("ace", 0.4309895833333, 0.5930555555556)
            ace.upgrade(["0-0-1", "0-0-2"])
        elif round == 35:
            ace.upgrade(["0-0-3"])
        elif round == 36:
            ace.upgrade(["1-0-3", "2-0-3"])
        elif round == 39:
            alch = Monkey("alch", 0.4330729166667, 0.7689814814815)
            alch.upgrade(["1-0-0", "2-0-0"])
        elif round == 41:
            alch.upgrade(["3-0-0", "3-1-0", "3-2-0"])
            village2 = Monkey("village", 0.3830729166667, 0.7152777777778)
        elif round == 42:
            village2.upgrade(["0-1-0", "0-2-0"])
        elif round == 43:
            village2.upgrade(["1-2-0", "2-2-0"])
        elif round == 54:
            ace.upgrade(["2-0-4"])
        elif round == 87:
            ace.upgrade(["2-0-5"])
