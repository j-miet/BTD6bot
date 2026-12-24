"""
[Resolution] 1920x1080
[Hero] Rosalia
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0

sub 0-0-0
sniper 0-2-2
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
            dart = Monkey("dart", 0.2611979166667, 0.3893518518519)
            dart.target("strong")
            dart2 = Monkey("dart", 0.48203125, 0.7689814814815)
        elif round == 7:
            sub = Monkey("sub", 0.6684895833333, 0.4412037037037)
        elif round == 8:
            dart3 = Monkey("dart", 0.3705729166667, 0.8134259259259)
        elif round == 10:
            sniper = Monkey("sniper", 0.5830729166667, 0.9680555555556)
            sniper.target("strong")
        elif round == 14:
            hero = Hero(0.3174479166667, 0.2134259259259)
            hero.special(2, 0.24453125, 0.2949074074074)
        elif round == 16:
            druid = Monkey("druid", 0.62265625, 0.774537037037)
            druid.upgrade(["0-1-0"])
        elif round == 19:
            hero.special(2, 0.4611979166667, 0.1597222222222)
        elif round == 20:
            hero.special(2, 0.24453125, 0.2949074074074)
        elif round == 21:
            ability(1)
            hero.special(1)
            hero.target("strong")
        elif round == 22:
            forward(1)
            druid.upgrade(["0-2-0", "0-3-0"])
            forward(1)
        elif round == 23:
            sniper.upgrade(["0-1-0"])
        elif round == 25:
            druid.upgrade(["1-3-0"])
        elif round == 28:
            sniper.upgrade(["0-1-1", "0-1-2", "0-2-2"])
        elif round == 29:
            sniper.target("first")
        elif round == 34:
            village1 = Monkey("village", 0.3174479166667, 0.1069444444444)
        elif round == 38:
            ace = Monkey("ace", 0.2309895833333, 0.2106481481481)
            ace.upgrade(["0-0-1", "0-0-2", "0-0-3", "1-0-3", "2-0-3"])
            ace.center(0.52421875, 0.9847222222222)
        elif round == 39:
            hero.special(1)
            hero.special(2, 0.1669270833333, 0.2597222222222)
        elif round == 40:
            ability(2)
            ability(1)
        elif round == 41:
            alch = Monkey("alch", 0.2377604166667, 0.1449074074074)
            village2 = Monkey("village", 0.2575520833333, 0.0671296296296)
            village2.upgrade(["0-1-0", "0-2-0"])
        elif round == 42:
            village2.upgrade(["1-2-0", "2-2-0"])
        elif round == 45:
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
        elif round == 55:
            ace.upgrade(["2-0-4"])
        elif round == 88:
            ace.upgrade(["2-0-5"])
