"""
[Resolution] 1920x1080
[Hero] Psi
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-3-2
glue 0-5-2

sub 2-5-0
heli 5-0-2

alch 4-2-0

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
            dart1 = Monkey("dart", 0.3028645833333, 0.3236111111111)
            dart2 = Monkey("dart", 0.54765625, 0.3199074074074)
            dart3 = Monkey("dart", 0.81953125, 0.4143518518519)
        elif round == 8:
            dart2.upgrade(["0-1-0", "0-2-0"])
        elif round == 10:
            dart2.upgrade(["0-3-0"])
        elif round == 15:
            hero = Hero(0.7247395833333, 0.3180555555556)
            hero.target("strong")
        elif round == 21:
            hero.target("first")
            heli = Monkey("heli", 0.72265625, 0.0791666666667)
            heli.special(1, 0.2486979166667, 0.4143518518519)
        elif round == 23:
            hero.target("strong")
        elif round == 25:
            heli.upgrade(["1-0-0"])
        elif round == 26:
            sub = Monkey("sub", 0.68203125, 0.2773148148148)
        elif round == 27:
            sub.upgrade(["0-1-0", "0-2-0"])
        elif round == 28:
            heli.upgrade(["2-0-0"])
        elif round == 31:
            dart2.upgrade(["0-3-1", "0-3-2"])
        elif round == 34:
            heli.upgrade(["3-0-0"])
        elif round == 35:
            heli.upgrade(["3-0-1", "3-0-2"])
        elif round == 37:
            alch = Monkey("alch", 0.7893229166667, 0.0736111111111)
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 41:
            village = Monkey("village", 0.7653645833333, 0.2162037037037)
            village.upgrade(["0-1-0", "0-2-0"])
        elif round == 43:
            village.upgrade(["1-2-0", "2-2-0"])
        elif round == 52:
            heli.upgrade(["4-0-2"])
        elif round == 53:
            alch.upgrade(["3-1-0", "3-2-0"])
        elif round == 79:
            heli.upgrade(["5-0-2"])
        elif round == 81:
            village.upgrade(["2-3-0"])
            alch.upgrade(["4-2-0"])
        elif round == 94:
            sub.upgrade(["0-3-0", "0-4-0"])
        elif round == 95:
            sub.upgrade(["0-5-0", "1-5-0", "2-5-0"])
        elif round == 96:
            glue = Monkey("glue", 0.77265625, 0.3171296296296)
            glue.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-4-0"])
        elif round == 98:
            ability(2, 10)
            glue.upgrade(["0-5-0", "0-5-1", "0-5-2"])
        elif round == 99:
            ability(4, 2)
        elif round == 100:
            ability(3, 2)
