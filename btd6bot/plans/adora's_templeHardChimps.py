"""
[Resolution] 1920x1080
[Hero] Psi
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0
glue 0-2-3
bomb 2-0-5

sniper 5-5-5
sub 0-0-0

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
            sub = Monkey("sub", 0.2591145833333, 0.2189814814815)
            dart = Monkey("dart", 0.7559895833333, 0.5708333333333)
        elif round == 8:
            sniper1 = Monkey("sniper", 0.4716145833333, 0.4208333333333)
        elif round == 13:
            hero = Hero(0.4903645833333, 0.1875)
            hero.target("strong")
        elif round == 14:
            sniper2 = Monkey("sniper", 0.3997395833333, 0.424537037037)
        elif round == 16:
            sniper3 = Monkey("sniper", 0.4028645833333, 0.3134259259259)
            sniper3.target("strong")
        elif round == 19:
            sniper1.upgrade(["0-0-1", "0-0-2"])
        elif round == 22:
            sniper3.upgrade(["1-0-0"])
        elif round == 25:
            sniper1.upgrade(["0-1-2", "0-2-2"])
        elif round == 32:
            sniper1.upgrade(["0-2-3"])
        elif round == 37:
            sniper1.upgrade(["0-2-4"])
        elif round == 39:
            alch = Monkey("alch", 0.4934895833333, 0.4856481481481)
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 41:
            alch.upgrade(["3-1-0", "3-2-0"])
        elif round == 44:
            village = Monkey("village", 0.4997395833333, 0.3097222222222)
            village.upgrade(["1-0-0", "2-0-0"])
        elif round == 46:
            sniper2.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1", "0-3-2"])
        elif round == 48:
            alch.upgrade(["4-2-0"])
        elif round == 50:
            sniper2.upgrade(["0-4-2"])
        elif round == 57:
            sniper2.upgrade(["0-5-2"])
            sniper2.target("first")
        elif round == 59:
            sniper3.upgrade(["2-0-0", "3-0-0", "3-1-0", "3-2-0"])
        elif round == 70:
            sniper1.upgrade(["0-2-5"])
        elif round == 78:
            alch2 = Monkey("alch", 0.3486979166667, 0.4597222222222)
            alch2.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-1-0", "4-2-0"])
        elif round == 80:
            sniper3.upgrade(["4-2-0"])
        elif round == 84:
            sniper3.upgrade(["5-2-0"])
        elif round == 88:
            village.upgrade(["2-1-0", "2-2-0", "2-3-0"])
        elif round == 94:
            glue = Monkey("glue", 0.41328125, 0.1560185185185)
            glue.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3", "0-2-3"])
            glue.target("strong")
        elif round == 95:
            bomb = Monkey("bomb", 0.4080729166667, 0.224537037037)
            bomb.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "1-0-4", "2-0-4"])
        elif round == 98:
            ability(2, 10)
            bomb.upgrade(["2-0-5"])
