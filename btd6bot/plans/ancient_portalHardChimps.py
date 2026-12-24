"""
[Resolution] 1920x1080
[Hero] Quincy
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
ice 0-1-4
glue 0-2-3

sub 0-5-2
dartling 2-0-5

wizard 0-3-1
alch 3-0-0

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
            hero = Hero(0.62890625, 0.3976851851852)
        elif round == 10:
            dartling1 = Monkey("dartling", 0.6643229166667, 0.4328703703704)
            dartling1.target("locked", 0.5278645833333, 0.1347222222222)
        elif round == 12:
            dartling1.upgrade(["1-0-0"])
        elif round == 18:
            dartling1.upgrade(["1-0-1", "1-0-2"])
        elif round == 22:
            village1 = Monkey("village", 0.5778645833333, 0.3958333333333)
            wizard1 = Monkey("wizard", 0.6111979166667, 0.2458333333333)
        elif round == 27:
            wizard1.upgrade(["0-1-0", "0-2-0"])
            wizard1.target("strong")
        elif round == 35:
            wizard1.upgrade(["0-3-0", "0-3-1"])
        elif round == 37:
            village1.upgrade(["0-1-0", "0-2-0"])
        elif round == 40:
            ability(1)
        elif round == 41:
            dartling1.upgrade(["1-0-3"])
        elif round == 48:
            dartling1.upgrade(["1-0-4"])
            dartling1.target("independent")
        elif round == 49:
            dartling1.upgrade(["2-0-4"])
            village1.upgrade(["1-2-0", "2-2-0"])
        elif round == 50:
            alch1 = Monkey("alch", 0.5809895833333, 0.4717592592593)
            alch1.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 55:
            ice1 = Monkey("ice", 0.63984375, 0.3078703703704)
            ice1.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3"])
        elif round == 59:
            ice1.upgrade(["0-1-4"])
        elif round == 75:
            ability(1, 7)
        elif round == 76:
            ability(2, 1)
        elif round == 80:
            ability(1, 2)
        elif round == 81:
            ability(2, 12)
        elif round == 82:
            dartling1.upgrade(["2-0-5"])
        elif round == 84:
            village1.upgrade(["2-3-0"])
        elif round == 96:
            sub1 = Monkey("sub", 0.6278645833333, 0.6041666666667)
            sub1.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-4-0", "0-5-0"])
        elif round == 97:
            sub1.upgrade(["0-5-1", "0-5-2"])
            glue1 = Monkey("glue", 0.57265625, 0.2375)
            glue1.target("strong")
            glue1.upgrade(["0-0-1", "0-0-2"])
        elif round == 98:
            glue1.upgrade(["0-0-3", "0-1-3"])
            ability(1, 4)
            ability(2, 5)
            glue1.upgrade(["0-2-3"])
        elif round == 100:
            ability(3, 3)
            ability(1)
