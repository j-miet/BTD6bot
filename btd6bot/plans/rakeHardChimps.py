"""
[Resolution] 1920x1080
[Hero] Rosalia
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0

sub 1-0-2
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
            sub = Monkey("sub", 0.48984375, 0.3837962962963)
            dart = Monkey("dart", 0.5606770833333, 0.5337962962963)
        elif round == 8:
            sub.upgrade(["1-0-0"])
        elif round == 9:
            sub.upgrade(["1-0-1"])
        elif round == 10:
            sniper = Monkey("sniper", 0.3794270833333, 0.9115740740741)
        elif round == 15:
            hero = Hero(0.4502604166667, 0.5541666666667)
            hero.special(2, 0.5221354166667, 0.5430555555556)
        elif round == 18:
            ability(1, 8)
        elif round == 19:
            sub.upgrade(["1-0-2"])
        elif round == 23:
            sniper.upgrade(["0-1-0", "0-2-0"])
        elif round == 25:
            sniper.upgrade(["0-2-1", "0-2-2"])
        elif round == 27:
            hero.target("strong")
            hero.special(1)
        elif round == 33:
            village = Monkey("village", 0.3809895833333, 0.5606481481481)
            village.upgrade(["0-0-1", "0-0-2"])
        elif round == 34:
            ace = Monkey("ace", 0.3674479166667, 0.6708333333333)
            ace.upgrade(["0-0-1", "0-0-2"])
        elif round == 36:
            ace.upgrade(["0-0-3"])
            ace.center(0.59765625, 0.9171296296296)
        elif round == 37:
            bomb = Monkey("bomb", 0.5549479166667, 0.4041666666667)
            bomb.target("strong")
            ace.upgrade(["1-0-3", "2-0-3"])
        elif round == 38:
            ability(1, 3)
        elif round == 40:
            ability(2)
            ability(1)
        elif round == 41:
            village2 = Monkey("village", 0.31328125, 0.5782407407407)
            village2.upgrade(["0-1-0", "0-2-0"])
        elif round == 42:
            village2.upgrade(["1-2-0", "2-2-0"])
        elif round == 45:
            alch = Monkey("alch", 0.28515625, 0.6541666666667)
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
        elif round == 55:
            ace.upgrade(["2-0-4"])
        elif round == 87:
            ability(2, 3)
            ability(1, 3)
            ability(3, 8)
        elif round == 88:
            ace.upgrade(["2-0-5"])
