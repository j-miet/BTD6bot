"""
[Resolution] 1920x1080
[Hero] Striker
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0
bomb 0-5-1
glue 0-2-3

sniper 0-1-0
mortar 4-5-5

druid 1-3-0

village 2-2-0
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
            dart1 = Monkey("dart", 0.8283854166667, 0.2486111111111)
            sniper1 = Monkey("sniper", 0.60078125, 0.6643518518519)
            sniper1.target("strong")
        elif round == 8:
            sniper2 = Monkey("sniper", 0.63515625, 0.7180555555556)
        elif round == 10:
            druid = Monkey("druid", 0.5341145833333, 0.3013888888889)
        elif round == 13:
            Hero(0.4716145833333, 0.2847222222222)
        elif round == 14:
            druid.upgrade(["0-1-0"])
        elif round == 20:
            druid.upgrade(["0-2-0", "0-3-0"])
        elif round == 22:
            sniper1.upgrade(["0-1-0"])
        elif round == 24:
            druid.upgrade(["1-3-0"])
        elif round == 27:
            mortar1 = Monkey("mortar", 0.6747395833333, 0.1421296296296)
            mortar1.special(1, 0.4997395833333, 0.4810185185185)
        elif round == 31:
            mortar1.upgrade(["0-0-1", "0-0-2", "0-0-3"])
        elif round == 35:
            mortar2 = Monkey("mortar", 0.6122395833333, 0.0939814814815)
            mortar2.special(1, 0.4549479166667, 0.4939814814815)
            mortar2.upgrade(["0-1-0", "0-2-0", "0-3-0", "1-3-0"])
        elif round == 36:
            mortar2.upgrade(["2-3-0"])
        elif round == 37:
            mortar3 = Monkey("mortar", 0.55390625, 0.0476851851852)
            mortar3.special(1, 0.4549479166667, 0.4939814814815)
            mortar3.upgrade(["1-0-0", "2-0-0"])
        elif round == 39:
            bomb = Monkey("bomb", 0.4528645833333, 0.2273148148148)
            bomb.target("strong")
            bomb.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1"])
        elif round == 40:
            mortar3.upgrade(["3-0-0"])
            ability(1, 2)
        elif round == 41:
            mortar3.upgrade(["3-1-0", "3-2-0"])
            mortar1.upgrade(["0-1-3", "0-2-3"])
        elif round == 46:
            mortar2.upgrade(["2-4-0"])
        elif round == 49:
            mortar3.upgrade(["4-2-0"])
        elif round == 50:
            village = Monkey("village", 0.56328125, 0.2180555555556)
            village.upgrade(["0-1-0", "0-2-0"])
        elif round == 51:
            village.upgrade(["1-2-0", "2-2-0"])
        elif round == 75:
            mortar2.upgrade(["2-5-0"])
        elif round == 79:
            mortar1.upgrade(["0-2-4"])
        elif round == 80:
            ability(4, 12)
        elif round == 85:
            ability(4, 14)
        elif round == 87:
            ability(4, 14)
            ability(3)
        elif round == 88:
            ability(4, 14)
        elif round == 91:
            mortar1.upgrade(["0-2-5"])
        elif round == 92:
            glue = Monkey("glue", 0.5997395833333, 0.2680555555556)
            glue.target("strong")
            glue.upgrade(["0-0-1", "0-0-2", "0-0-3"])
        elif round == 93:
            glue.upgrade(["0-1-3", "0-2-3"])
        elif round == 94:
            bomb.upgrade(["0-4-1"])
        elif round == 98:
            ability(4, 14)
        elif round == 99:
            bomb.upgrade(["0-5-1"])
            ability(1, 3)
        elif round == 100:
            ability(5, 1)
            ability(5, 5)
            ability(5, 9)
            ability(5, 13)
            ability(4, 14)
