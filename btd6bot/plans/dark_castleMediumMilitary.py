"""
[Resolution] 1920x1080
[Hero] Obyn
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
sniper 2-3-5
sub 2-0-2
boat 4-2-0
mortar 0-2-3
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
            hero = Hero(0.44765625, 0.4134259259259)
            hero.target("strong")
        elif round == 4:
            boat = Monkey("boat", 0.57890625, 0.3986111111111)
        elif round == 8:
            boat.upgrade(["0-1-0"])
        elif round == 9:
            boat.upgrade(["1-1-0"])
        elif round == 11:
            boat.upgrade(["2-1-0"])
        elif round == 13:
            boat.upgrade(["2-2-0"])
        elif round == 15:
            sub = Monkey("sub", 0.6268229166667, 0.3958333333333)
        elif round == 18:
            sub.upgrade(["1-0-0", "1-0-1"])
        elif round == 19:
            sub.upgrade(["2-0-1"])
        elif round == 22:
            sub.upgrade(["2-0-2"])
        elif round == 24:
            ability(1)
        elif round == 31:
            boat.upgrade(["3-2-0"])
        elif round == 32:
            sniper = Monkey("sniper", 0.7559895833333, 0.4523148148148)
        elif round == 33:
            ability(1)
            sniper.upgrade(["0-1-0", "0-2-0"])
        elif round == 34:
            sniper.upgrade(["0-2-1", "0-2-2"])
        elif round == 36:
            ability(1)
        elif round == 37:
            sniper.upgrade(["0-2-3"])
        elif round == 39:
            sub.sell()
            sniper.upgrade(["0-2-4"])
            ability(1)
        elif round == 40:
            ability(1)
        elif round == 49:
            sniper.upgrade(["0-2-5"])
        elif round == 50:
            sniper2 = Monkey("sniper", 0.7591145833333, 0.5282407407407)
            sniper2.upgrade(["0-1-0", "0-2-0", "0-3-0"])
            sniper2.target("strong")
        elif round == 51:
            sniper2.upgrade(["1-3-0", "2-3-0"])
        elif round == 57:
            mortar = Monkey("mortar", 0.7309895833333, 0.2115740740741)
            mortar.special(1, 0.3486979166667, 0.5078703703704)
            mortar.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3", "0-2-3"])
        elif round == 59:
            boat.upgrade(["4-2-0"])
