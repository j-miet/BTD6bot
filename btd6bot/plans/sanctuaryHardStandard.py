"""
[Resolution] 1920x1080
[Hero] Psi
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0

sniper 1-5-5
sub 2-0-2

alch 4-2-0

village 2-0-2
_______________________________________
Some lives will be lost in early game.
"""

from ._plan_imports import *


def play(data):
    BEGIN, END = menu_start.load(*data)
    round = BEGIN - 1
    map_start = time()
    while round < END + 1:
        round = Rounds.round_check(round, map_start, data[2])
        if round == BEGIN:
            sniper1 = Monkey("sniper", 0.7497395833333, 0.8337962962963)
            sniper1.target("strong")
            dart1 = Monkey("dart", 0.6466145833333, 0.4023148148148)
        elif round == 5:
            sub = Monkey("sub", 0.5591145833333, 0.1560185185185)
        elif round == 6:
            sub.upgrade(["1-0-0"], cpos=(0.4830729166667, 0.1800925925926))
        elif round == 9:
            sub.upgrade(["1-0-1"], cpos=(0.5643229166667, 0.1634259259259))
        elif round == 10:
            sniper1.target("first", cpos=(0.7486979166667, 0.8226851851852))
        elif round == 11:
            sub.upgrade(["2-0-1"], cpos=(0.4143229166667, 0.1726851851852))
        elif round == 12:
            dart2 = Monkey("dart", 0.14453125, 0.2800925925926)
        elif round == 16:
            hero = Hero(0.3830729166667, 0.1078703703704)
            hero.target("strong")
        elif round == 21:
            sub.upgrade(["2-0-2"], cpos=(0.55703125, 0.1763888888889))
        elif round == 25:
            sniper1.upgrade(["0-0-1", "0-0-2"], cpos=(0.6861979166667, 0.7930555555556))
        elif round == 26:
            sniper2 = Monkey("sniper", 0.4236979166667, 0.9115740740741)
        elif round == 27:
            sniper2.upgrade(["1-0-0"], cpos=(0.50390625, 0.900462962963))
        elif round == 29:
            sniper1.upgrade(["0-1-2", "0-2-2"], cpos=(0.6893229166667, 0.7763888888889))
        elif round == 34:
            sniper1.upgrade(["0-2-3"], cpos=(0.7486979166667, 0.8393518518519))
        elif round == 38:
            sniper1.upgrade(["0-2-4"], cpos=(0.74453125, 0.8282407407407))
        elif round == 39:
            village = Monkey("village", 0.7549479166667, 0.9152777777778)
        elif round == 41:
            village.upgrade(["0-0-1", "0-0-2", "1-0-2", "2-0-2"], cpos=(0.64453125, 0.8467592592593))
        elif round == 43:
            alch = Monkey("alch", 0.70390625, 0.8449074074074)
        elif round == 45:
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"], cpos=(0.81171875, 0.9069444444444))
        elif round == 46:
            alch.upgrade(["4-2-0"], cpos=(0.7736979166667, 0.8949074074074))
        elif round == 53:
            sniper1.upgrade(["0-2-5"], cpos=(0.6872395833333, 0.7800925925926))
        elif round == 54:
            sniper3 = Monkey("sniper", 0.6434895833333, 0.8643518518519)
        elif round == 55:
            sniper3.upgrade(["0-0-1", "0-0-2", "0-1-2", "0-2-2", "0-3-2"], cpos=(0.6778645833333, 0.8949074074074))
        elif round == 59:
            sniper3.upgrade(["0-4-2"], cpos=(0.6768229166667, 0.9171296296296))
        elif round == 69:
            sniper3.upgrade(["0-5-2"], cpos=(0.7872395833333, 0.9726851851852))
            sniper3.target("first")
