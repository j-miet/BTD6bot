"""
[Resolution] 1920x1080
[Hero] Psi
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0
glue 0-2-4
desperado 5-2-0

sniper 1-0-0
boat 5-2-0
ace 5-0-2

alch 4-0-1
mermonkey 4-0-0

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
            sub = Monkey("sub", 0.2059895833333, 0.5226851851852)
            dart = Monkey("dart", 0.6986979166667, 0.4986111111111)
        elif round == 8:
            sub.upgrade(["0-0-1"])
        elif round == 13:
            hero = Hero(0.2184895833333, 0.4115740740741)
            hero.target("strong")
        elif round == 16:
            boat = Monkey("boat", 0.2549479166667, 0.5375)
            boat.upgrade(["1-0-0"])
        elif round == 18:
            boat.upgrade(["2-0-0"])
        elif round == 21:
            hero.target("first")
            sniper = Monkey("sniper", 0.32578125, 0.2726851851852)
            sniper.target("strong")
        elif round == 22:
            sniper.upgrade(["1-0-0"])
        elif round == 23:
            hero.target("strong")
        elif round == 31:
            sniper.target("first")
            ability(1, 2)
            boat.upgrade(["3-0-0"])
        elif round == 33:
            sniper.target("strong")
            boat.upgrade(["3-1-0", "3-2-0"])
        elif round == 41:
            village = Monkey("village", 0.3153645833333, 0.4023148148148)
            village.upgrade(["0-1-0", "0-2-0"])
        elif round == 45:
            boat.upgrade(["4-2-0"])
        elif round == 57:
            boat.upgrade(["5-2-0"])
        elif round == 58:
            village.upgrade(["1-2-0", "2-2-0"])
        elif round == 65:
            ace = Monkey("ace", 0.41328125, 0.4393518518519)
            ace.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-0-1", "4-0-2"])
        elif round == 77:
            mermonkey = Monkey("mermonkey", 0.3341145833333, 0.5282407407407)
            mermonkey.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0"])
        elif round == 84:
            ace.upgrade(["5-0-2"])
        elif round == 89:
            village.upgrade(["2-3-0"])
        elif round == 93:
            desperado = Monkey("desperado", 0.2591145833333, 0.4023148148148)
            desperado.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0"])
        elif round == 94:
            desperado.upgrade(["5-0-0", "5-1-0", "5-2-0"])
            glue = Monkey("glue", 0.2111979166667, 0.4412037037037)
            glue.target("strong")
        elif round == 95:
            glue.upgrade(["0-1-0", "0-2-0", "0-2-1", "0-2-2", "0-2-3"])
        elif round == 96:
            glue.upgrade(["0-2-4"])
        elif round == 97:
            alch = Monkey("alch", 0.46953125, 0.3541666666667)
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-0-1"])
        elif round == 98:
            ability(2, 9)
