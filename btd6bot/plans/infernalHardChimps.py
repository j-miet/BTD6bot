"""
[Resolution] 1920x1080
[Hero] Quincy
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-2

sniper 0-1-0
sub 2-5-0
heli 2-0-5

alch 4-0-1
mermonkey 2-0-4

village 2-3-0
_______________________________________
-Apache prime for dps
-Pre-Emptive Strike for ddts, late game moab damage, and round 100.
"""

from ._plan_imports import *


def play(data):
    BEGIN, END = menu_start.load(*data)
    round = BEGIN - 1
    map_start = time()
    while round < END + 1:
        round = Rounds.round_check(round, map_start, data[2])
        if round == BEGIN:
            hero = Hero(0.4341145833333, 0.6458333333333)
        elif round == 7:
            dart = Monkey("dart", 0.25078125, 0.2587962962963)
        elif round == 9:
            sniper = Monkey("sniper", 0.6466145833333, 0.7791666666667)
        elif round == 10:
            sniper.target("strong")
        elif round == 15:
            ability(1, 4.5)
        elif round == 16:
            heli = Monkey("heli", 0.8153645833333, 0.5125)
            heli.special(1, 0.44140625, 0.5532407407407)
        elif round == 20:
            heli.upgrade(["1-0-0"])
        elif round == 21:
            heli.upgrade(["2-0-0"])
        elif round == 27:
            heli.upgrade(["3-0-0"])
        elif round == 32:
            sniper.upgrade(["0-1-0"])
            sniper.target("first")
        elif round == 34:
            village = Monkey("village", 0.82265625, 0.6189814814815)
        elif round == 35:
            village.upgrade(["0-1-0", "0-2-0"])
        elif round == 36:
            heli.upgrade(["3-0-1", "3-0-2"])
        elif round == 37:
            alch1 = Monkey("alch", 0.83203125, 0.4282407407407)
            alch1.upgrade(["1-0-0", "2-0-0"])
        elif round == 38:
            alch1.upgrade(["3-0-0"])
        elif round == 40:
            ability(1, 2)
        elif round == 41:
            village.upgrade(["1-2-0", "2-2-0"])
        elif round == 47:
            ability(1, 1.75)
        elif round == 49:
            ability(1, 4.5)
        elif round == 50:
            ability(1, 8)
        elif round == 51:
            heli.upgrade(["4-0-2"])
        elif round == 53:
            alch1.upgrade(["4-0-0", "4-1-0", "4-2-0"])
        elif round == 79:
            heli.upgrade(["5-0-2"])
        elif round == 81:
            village.upgrade(["2-3-0"])
        elif round == 94:
            sub = Monkey("sub", 0.27265625, 0.7578703703704)
            sub.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-4-0", "0-5-0", "1-5-0", "2-5-0"])
            dart.upgrade(["0-0-1", "0-0-2"])
        elif round == 96:
            alch2 = Monkey("alch", 0.45390625, 0.6986111111111)
            alch2.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-1-0", "4-2-0"])
            hero.target("strong")
        elif round == 97:
            mermonkey = Monkey("mermonkey", 0.4361979166667, 0.3523148148148)
            mermonkey.upgrade(["0-0-1", "0-0-2", "0-0-3"])
        elif round == 98:
            mermonkey.upgrade(["0-0-4", "1-0-4", "2-0-4"])
            mermonkey.special(1, 0.37265625, 0.4560185185185)
        elif round == 100:
            ability(3, 2)
            ability(1, 10)
