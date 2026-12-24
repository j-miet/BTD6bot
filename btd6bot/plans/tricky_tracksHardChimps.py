"""
[Resolution] 1920x1080
[Hero] Etienne
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0
boomer 0-2-4
tack 2-0-4
ice 5-2-0
glue 0-2-4

sniper 4-1-2

wizard 5-3-2
alch 4-2-0
mermonkey 4-3-2

village 4-0-2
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
            dart1 = Monkey("dart", 0.3919270833333, 0.3384259259259)
            dart2 = Monkey("dart", 0.4169270833333, 0.4087962962963)
            dart3 = Monkey("dart", 0.52265625, 0.5791666666667)
        if round == 7:
            dart3.upgrade(["0-1-0"])
        elif round == 9:
            mermonkey1 = Monkey("mermonkey", 0.4924479166667, 0.5236111111111)
        elif round == 10:
            mermonkey2 = Monkey("mermonkey", 0.30390625, 0.2439814814815)
        elif round == 13:
            hero = Hero(0.45703125, 0.5587962962963)
        elif round == 14:
            wizard = Monkey("wizard", 0.38671875, 0.4402777777778)
            wizard.target("close")
        elif round == 15:
            wizard.upgrade(["1-0-0"])
        elif round == 17:
            wizard.upgrade(["2-0-0"])
        elif round == 18:
            ability(1, 3.5)
        elif round == 19:
            sniper = Monkey("sniper", 0.3049479166667, 0.7347222222222)
            sniper.target("strong")
        elif round == 20:
            sniper2 = Monkey("sniper", 0.6861979166667, 0.7087962962963)
        elif round == 21:
            mermonkey3 = Monkey("mermonkey", 0.5611979166667, 0.7310185185185)
        elif round == 22:
            sniper.upgrade(["1-0-0"])
        elif round == 23:
            ability(1)
        elif round == 24:
            sniper.upgrade(["1-0-1"])
        elif round == 26:
            sniper.upgrade(["1-0-2"])
        elif round == 27:
            ability(1, 5.5)
        elif round == 30:
            wizard.upgrade(["3-0-0"])
        elif round == 31:
            mermonkey4 = Monkey("mermonkey", 0.3502604166667, 0.4773148148148)
            mermonkey4.upgrade(["0-0-1"])
        elif round == 32:
            mermonkey4.upgrade(["1-0-1", "2-0-1"])
            sniper2.upgrade(["0-1-0"])
        elif round == 34:
            mermonkey3.upgrade(["0-0-1", "0-1-1", "0-2-1"])
        elif round == 35:
            mermonkey4.upgrade(["3-0-1"])
        elif round == 36:
            ability(1)
            wizard.upgrade(["3-1-0", "3-2-0"])
            wizard.target("first")
        elif round == 38:
            sniper.upgrade(["2-0-2"])
        elif round == 39:
            sniper.upgrade(["3-0-2"])
        elif round == 40:
            ability(1)
        elif round == 41:
            village = Monkey("village", 0.42109375, 0.6180555555556)
            village.upgrade(["1-0-0"])
        elif round == 42:
            village.upgrade(["2-0-0"])
        elif round == 49:
            wizard.upgrade(["4-2-0"])
        elif round == 51:
            village.upgrade(["3-0-0", "4-0-0", "4-0-1", "4-0-2"])
            mermonkey4.upgrade(["3-0-2"])
            mermonkey3.upgrade(["0-3-1", "0-3-2"])
            mermonkey5 = Monkey("mermonkey", 0.3143229166667, 0.5199074074074)
        elif round == 52:
            ability(2, 2)
        elif round == 53:
            mermonkey5.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1", "0-3-2"])
            mermonkey1.upgrade(["0-1-0", "0-2-0", "0-2-1", "0-2-2"])  # skip 0-3-2
        elif round == 54:
            ability(1)
            mermonkey6 = Monkey("mermonkey", 0.52734375, 0.7773148148148)
            mermonkey6.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1", "0-3-2"])
        elif round == 55:
            mermonkey7 = Monkey("mermonkey", 0.48671875, 0.6125)
            mermonkey7.upgrade(["0-1-0", "0-2-0"])
        elif round == 56:
            ability(2)
            mermonkey7.upgrade(["0-3-0", "0-3-1", "0-3-2"])
        elif round == 60:
            ability(2)
            ability(1)
            mermonkey4.upgrade(["4-0-2"])
        elif round == 61:
            ice = Monkey("ice", 0.4263020833333, 0.6921296296296)
            ice.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 62:
            ice.upgrade(["4-0-0", "4-1-0", "4-2-0"])
        elif round == 63:
            ability(1)
            ice2 = Monkey("ice", 0.3565104166667, 0.4050925925926)
            ice2.upgrade(["1-0-0", "2-0-0"])
            ability(2, 6.5)
            ice2.upgrade(["3-0-0", "3-1-0"])
        elif round == 65:
            ice2.upgrade(["4-1-0", "4-2-0"])
            ability(2, 16.5)
        elif round == 68:
            ability(1, 2)
            ability(2, 4)
        elif round == 75:
            ability(1)
            ability(2, 6)
        elif round == 77:
            ability(1, 6)
        elif round == 78:
            ability(2)
            ability(1, 12)
            ability(2, 27)
        elif round == 79:
            wizard.upgrade(["5-2-0"])
        elif round == 80:
            ability(1)
        elif round == 81:
            glue = Monkey("glue", 0.5205729166667, 0.4810185185185)
            glue.target("strong")
            glue.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3"])
        elif round == 87:
            ability(1)
        elif round == 88:
            ability(2)
        elif round == 89:
            ice.upgrade(["5-2-0"])
            glue.upgrade(["0-2-3"])
        elif round == 91:
            glue.upgrade(["0-2-4"])
        elif round == 93:
            ice3 = Monkey("ice", 0.4466145833333, 0.3736111111111)
            ice3.upgrade(["0-1-0", "0-2-0", "0-3-0"])
        elif round == 94:
            ability(2)
            ability(1)
            forward(1)
            ice3.upgrade(["0-4-0", "1-4-0", "2-4-0"])
            tack = Monkey("tack", 0.3768229166667, 0.649537037037)
            forward(1)
            tack.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "1-0-4", "2-0-4"])
        elif round == 95:
            boomer = Monkey("boomer", 0.34453125, 0.6921296296296)
            boomer.target("strong")
            boomer.upgrade(["0-0-1", "0-0-2", "0-0-3"])
            ability(3, 11)
            ability(2, 14)
        elif round == 96:
            boomer.upgrade(["0-0-4", "0-1-4", "0-2-4"])
            alch = Monkey("alch", 0.3940104166667, 0.7069444444444)
            ability(3, 12)
        elif round == 97:
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-1-0", "4-2-0"])
        elif round == 98:
            ability(1)
            ability(2)
            ability(3, 2.5)
            sniper.upgrade(["4-0-2"])
            forward(1)
            tack = Monkey("tack", 0.53671875, 0.5263888888889)
            tack.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "1-0-4", "2-0-4"])
            tack2 = Monkey("tack", 0.2856770833333, 0.5643518518519)
            tack2.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "1-0-4", "2-0-4"])
            forward(1)
        elif round == 99:
            ability(3, 2.25)
            forward(1)
            tack3 = Monkey("tack", 0.3138020833333, 0.4550925925926)
            tack3.upgrade(["0-0-1", "0-0-2", "0-0-3", "1-0-3", "2-0-3"])
            forward(1)
        elif round == 100:
            ability(1, 1)
