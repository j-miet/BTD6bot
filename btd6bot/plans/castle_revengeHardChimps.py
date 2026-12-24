"""
[Resolution] 1920x1080
[Hero] Gwen
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 3-2-0
tack 2-0-3

sniper 5-5-5
sub 0-0-0

alch 5-2-0

village 2-0-2
_______________________________________
Round 40 has some rng.
On round 83 hero is manually leveled up to in order to increase consistency.
Some late data like 87, 89, 90 and 95 might also cause issues if gwen's heat up timing is off.
"""

from ._plan_imports import *


def play(data):
    BEGIN, END = menu_start.load(*data)
    round = BEGIN - 1
    map_start = time()
    while round < END + 1:
        round = Rounds.round_check(round, map_start, data[2])
        if round == BEGIN:
            dart1 = Monkey("dart", 0.6263020833333, 0.2560185185185)
            dart2 = Monkey("dart", 0.5986979166667, 0.5189814814815)
            dart3 = Monkey("dart", 0.61171875, 0.7236111111111)
        elif round == 8:
            sub = Monkey("sub", 0.1497395833333, 0.2884259259259)
        elif round == 9:
            dart4 = Monkey("dart", 0.1403645833333, 0.7291666666667)
        elif round == 11:
            sniper1 = Monkey("sniper", 0.5278645833333, 0.3986111111111)
            sniper1.target("strong")
        elif round == 13:
            sniper2 = Monkey("sniper", 0.52578125, 0.450462962963)
            sniper2.target("strong")
        elif round == 14:
            sniper3 = Monkey("sniper", 0.52265625, 0.5041666666667)
            sniper3.target("strong")
        elif round == 17:
            hero = Hero(0.5653645833333, 0.4949074074074)
            hero.target("strong")
        elif round == 18:
            dart3.upgrade(["1-0-0"])
        elif round == 19:
            dart3.upgrade(["2-0-0"])
        elif round == 20:
            dart3.upgrade(["3-0-0"])
        elif round == 21:
            dart3.upgrade(["3-1-0", "3-2-0"])
        elif round == 23:
            sniper1.upgrade(["0-0-1"])
        elif round == 24:
            sniper1.upgrade(["0-1-1"])
        elif round == 26:
            sniper1.upgrade(["0-1-2"])
        elif round == 27:
            sniper1.upgrade(["0-2-2"])
            sniper1.target("first")
        elif round == 28:
            sniper3.upgrade(["1-0-0"])
        elif round == 34:
            ability(1, 1)
            sniper1.upgrade(["0-2-3"])
        elif round == 36:
            ability(1, 5)
        elif round == 38:
            ability(1, 3)
        elif round == 39:
            sniper1.upgrade(["0-2-4"])
            sniper3.upgrade(["2-0-0"])
        elif round == 40:
            ability(1)
        elif round == 41:
            village = Monkey("village", 0.50078125, 0.3319444444444)
            village.upgrade(["0-0-1", "0-0-2"])
            sniper2.upgrade(["0-1-0", "0-2-0"])
        elif round == 42:
            sniper2.upgrade(["0-3-0"])
            sniper2.target("first")
        elif round == 43:
            sniper2.upgrade(["0-3-1", "0-3-2"])
        elif round == 44:
            alch = Monkey("alch", 0.4924479166667, 0.4319444444444)
            alch.upgrade(["1-0-0", "2-0-0"])
        elif round == 45:
            alch.upgrade(["3-0-0", "3-1-0", "3-2-0"])
        elif round == 47:
            ability(1)
            alch.upgrade(["4-2-0"])
        elif round == 50:
            sniper2.upgrade(["0-4-2"])
        elif round == 51:
            village.upgrade(["1-0-2", "2-0-2"])
        elif round == 59:
            sniper1.upgrade(["0-2-5"])
        elif round == 69:
            sniper2.upgrade(["0-5-2"])
            sniper2.target("first")
        elif round == 71:
            sniper3.upgrade(["3-0-0", "3-1-0", "3-2-0"])
        elif round == 75:
            sniper3.upgrade(["4-2-0"])
        elif round == 82:
            ability(1, 5)
        elif round == 83:
            click(0.5627604166667, 0.4939814814815)
            wait(1)
            click(0.1190104166667, 0.6402777777778)
            wait(1)
            click(0.3106770833333, 0.4430555555556)
            ability(1, 8)
            ability(2, 13)
        elif round == 87:
            ability(1, 7)
        elif round == 89:
            ability(1, 1)
            alch.upgrade(["5-2-0"])
        elif round == 90:
            ability(1, 2)
            ability(2)
        elif round == 91:
            sniper4 = Monkey("sniper", 0.4684895833333, 0.3865740740741)
            sniper4.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1", "0-3-2"])
            sniper5 = Monkey("sniper", 0.4872395833333, 0.4921296296296)
        elif round == 92:
            sniper5.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1", "0-3-2"])
            sniper6 = Monkey("sniper", 0.4518229166667, 0.4902777777778)
        elif round == 93:
            sniper6.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1", "0-3-2"])
        elif round == 95:
            ability(1, 10)
            ability(2, 12)
            ability
        elif round == 99:
            ability(2, 1)
            sniper3.upgrade(["5-2-0"])
            tack = Monkey("tack", 0.59296875, 0.300462962963)
        elif round == 100:
            tack.upgrade(["0-0-1", "0-0-2", "0-0-3", "1-0-3", "2-0-3"])
