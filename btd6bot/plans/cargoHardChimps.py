"""
[Resolution] 1920x1080
[Hero] Obyn
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-3-0

sniper 2-2-5

super 3-0-2
alch 5-2-0

village 2-0-2
_______________________________________
Some rng in early game rounds due to Obyn's totem placements
"""

from ._plan_imports import *


def play(data):
    BEGIN, END = menu_start.load(*data)
    round = BEGIN - 1
    map_start = time()
    while round < END + 1:
        round = Rounds.round_check(round, map_start, data[2])
        if round == BEGIN:
            dart = Monkey("dart", 0.22734375, 0.2282407407407)
            dart2 = Monkey("dart", 0.40234375, 0.2319444444444)
            dart3 = Monkey("dart", 0.58359375, 0.2300925925926)
        elif round == 7:
            dart.target("strong")
            dart3.upgrade(["0-1-0"])
        elif round == 9:
            sniper = Monkey("sniper", 0.7153645833333, 0.3171296296296)
        elif round == 10:
            dart3.upgrade(["0-2-0"])
            sniper.target("strong")
        elif round == 11:
            sniper.target("first")
        elif round == 13:
            hero = Hero(0.62578125, 0.3356481481481)
        elif round == 15:
            dart3.upgrade(["0-3-0"])
        elif round == 20:
            village = Monkey("village", 0.6440104166667, 0.4087962962963)
        elif round == 21:
            ability(1)
        elif round == 24:
            ability(1)
        elif round == 25:
            village.upgrade(["0-0-1", "0-0-2"])
        elif round == 27:
            sniper.upgrade(["0-0-1", "0-0-2"])
        elif round == 28:
            sniper.upgrade(["0-1-2", "0-2-2"])
            ability(1)
        elif round == 34:
            sniper.upgrade(["0-2-3"])
        elif round == 37:
            ability(1, 10)
        elif round == 38:
            sniper.upgrade(["0-2-4"])
        elif round == 39:
            wait(1)
            click(0.61953125, 0.7967592592593)
            wait(0.5)
            click(0.67578125, 0.8615740740741)
            wait(1)
            alch = Monkey("alch", 0.7184895833333, 0.4319444444444)
            alch.upgrade(["1-0-0", "2-0-0"])
        elif round == 40:
            alch.upgrade(["3-0-0"])
            ability(1)
        elif round == 41:
            alch.upgrade(["3-1-0", "3-2-0"])
        elif round == 42:
            village.upgrade(["1-0-2", "2-0-2"])
        elif round == 50:
            sniper.upgrade(["0-2-5"])
        elif round == 51:
            super = Monkey("super", 0.61640625, 0.4967592592593)
        elif round == 54:
            super.upgrade(["1-0-0", "2-0-0"])
        elif round == 55:
            alch.upgrade(["4-2-0"])
        elif round == 62:
            super.upgrade(["2-0-1"])
        elif round == 63:
            ability(1, 12)
        elif round == 65:
            ability(1, 22)
        elif round == 68:
            super.upgrade(["3-0-1"])
        elif round == 70:
            super.upgrade(["3-0-2"])
        elif round == 80:
            ability(1)
        elif round == 82:
            ability(1)
        elif round == 83:
            ability(1)
        elif round == 84:
            ability(1, 8)
            alch.upgrade(["5-2-0"])
        elif round == 88:
            super2 = Monkey("super", 0.6309895833333, 0.5912037037037)
            super2.upgrade(["1-0-0", "2-0-0"])
        elif round == 94:
            super2.upgrade(["3-0-0", "3-0-1", "3-0-2"])
        elif round == 95:
            sniper2 = Monkey("sniper", 0.71953125, 0.2652777777778)
            sniper2.target("strong")
            sniper2.upgrade(["1-0-0", "2-0-0", "2-0-1", "2-0-2", "2-0-3"])
        elif round == 96:
            sniper2.upgrade(["2-0-4"])
        elif round == 97:
            sniper3 = Monkey("sniper", 0.6919270833333, 0.2273148148148)
            sniper3.upgrade(["0-0-1", "0-0-2", "0-0-3", "1-0-3"])
        elif round == 98:
            sniper3.upgrade(["2-0-3", "2-0-4"])
            sniper4 = Monkey("sniper", 0.71796875, 0.525462962963)
            sniper4.upgrade(["0-0-1", "0-0-2", "0-0-3", "1-0-3", "2-0-3"])
        elif round == 99:
            sniper4.upgrade(["2-0-4"])
        elif round == 100:
            hero.special(1, 0.51171875, 0.3560185185185)
            ability(2)
            ability(1)
