"""
[Resolution] 1920x1080
[Hero] Sauda
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
glue 0-2-4

sniper 4-2-0
heli 5-0-5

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
            hero = Hero(0.30703125, 0.4486111111111)
        elif round == 8:
            sniper1 = Monkey("sniper", 0.3497395833333, 0.4912037037037)
            sniper1.target("strong")
        elif round == 15:
            heli1 = Monkey("heli", 0.3481770833333, 0.2282407407407)
        elif round == 19:
            heli1.upgrade(["1-0-0"])
        elif round == 21:
            heli1.upgrade(["2-0-0"])
        elif round == 27:
            heli1.upgrade(["3-0-0"])
        elif round == 31:
            village1 = Monkey("village", 0.3263020833333, 0.3569444444444)
            village1.upgrade(["0-1-0"])
        elif round == 35:
            village1.upgrade(["0-2-0"])
        elif round == 36:
            heli2 = Monkey("heli", 0.2408854166667, 0.3023148148148)
        elif round == 37:
            heli2.upgrade(["1-0-0", "2-0-0"])
        elif round == 38:
            heli2.upgrade(["2-0-1", "2-0-2"])
        elif round == 41:
            heli2.upgrade(["2-0-3"])
            heli1.upgrade(["3-0-1", "3-0-2"])
        elif round == 48:
            heli2.upgrade(["2-0-4"])
        elif round == 57:
            heli1.upgrade(["4-0-2"])
        elif round == 59:
            village1.upgrade(["1-2-0", "2-2-0"])
        elif round == 81:
            heli1.upgrade(["5-0-2"])
        elif round == 89:
            village1.upgrade(["2-3-0"])
        elif round == 94:
            heli2.upgrade(["2-0-5"])
        elif round == 95:
            glue1 = Monkey("glue", 0.26796875, 0.3949074074074)
            glue1.upgrade(["0-1-0", "0-2-0", "0-2-1", "0-2-2", "0-2-3"])
        elif round == 96:
            glue1.upgrade(["0-2-4"])
            sniper1.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 98:
            sniper1.upgrade(["4-0-0", "4-1-0", "4-2-0"])
