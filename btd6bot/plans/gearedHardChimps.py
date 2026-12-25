"""
[Resolution] 1920x1080
[Hero] Rosalia
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0

sniper 1-3-2
heli 5-0-5

ninja 0-4-0
alch 3-2-0

village 2-4-2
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
            change_autostart()
            dart1 = Monkey("dart", 0.18359375, 0.5726851851852)
            sniper1 = Monkey("sniper", 0.2856770833333, 0.5800925925926)
            sniper1.target("strong")
            forward()
            end_round(13)
        elif round == 7:
            dart2 = Monkey("dart", 0.1841145833333, 0.5689814814815)
            end_round(12)
        elif round == 8:
            wait(15)
            sniper2 = Monkey("sniper", 0.5778645833333, 0.3615740740741)
            sniper2.target("strong")
            end_round()
        elif round == 9:
            end_round(11)
        elif round == 10:
            dart3 = Monkey("dart", 0.1825520833333, 0.5708333333333)
            end_round(16)
        elif round == 11:
            wait(13)
            sniper3 = Monkey("sniper", 0.5497395833333, 0.7550925925926)
            sniper3.target("strong")
            end_round()
        elif round == 12:
            change_autostart()
        elif round == 13:
            wait(2)
            sniper4 = Monkey("sniper", 0.4315104166667, 0.8921296296296)
        elif round == 15:
            wait(2)
            sniper5 = Monkey("sniper", 0.5440104166667, 0.7513888888889)
        elif round == 17:
            change_autostart()
            end_round(6)
        elif round == 18:
            hero = Hero(0.43984375, 0.9365740740741)
            wait(8)
            hero.special(2, x=0.1864583333333, y=0.6175925925926, cpos=(0.26796875, 0.8328703703704))
            hero.special(1)
            end_round(3)
        elif round == 19:
            wait(10)
            sniper1.upgrade(["1-0-0"], cpos=(0.43828125, 0.800462962963))
            end_round()
        elif round == 20:
            wait(7)
            hero.special(2, x=0.1890625, y=0.5611111111111, cpos=(0.2700520833333, 0.3199074074074))
            end_round(3)
        elif round == 21:
            end_round(8)
        elif round == 22:
            ability(1, 1)
            wait(7)
            sniper5.upgrade(["0-1-0", "0-2-0"], cpos=(0.54296875, 0.7393518518519))
            end_round()
        elif round == 23:
            end_round(6)
        elif round == 24:
            wait(8)
            sniper5.upgrade(["0-2-1"], cpos=(0.3263020833333, 0.7412037037037))
            end_round()
        elif round == 25:
            end_round(10)
        elif round == 26:
            sniper5.upgrade(["0-2-2"], cpos=(0.2825520833333, 0.5763888888889))
            wait(9)
            hero.special(2, x=0.1895833333333, y=0.6138888888889, cpos=(0.2731770833333, 0.8310185185185))
            end_round(3)
        elif round == 27:
            end_round(15)
        elif round == 28:
            wait(7)
            hero.special(2, x=0.1859375, y=0.5472222222222, cpos=(0.2700520833333, 0.3347222222222))
            end_round(3)
        elif round == 29:
            end_round(6)
        elif round == 30:
            end_round(12)
        elif round == 31:
            wait(2)
            sniper5.upgrade(["0-3-2"], cpos=(0.5424479166667, 0.7467592592593))
            end_round(5)
        elif round == 32:
            end_round(11)
        elif round == 33:
            end_round(13)
        elif round == 34:
            wait(15)
            hero.special(2, x=0.1869791666667, y=0.6222222222222, cpos=(0.2705729166667, 0.8300925925926))
            heli1 = Monkey("heli", 0.43515625, 0.8384259259259)
            heli1.special(1, 0.1356770833333, 0.5532407407407)
            end_round(3)
        elif round == 35:
            heli1.upgrade(["1-0-0", "2-0-0"], cpos=(0.4388020833333, 0.8106481481481))
            end_round(6)
        elif round == 36:
            wait(11)
            hero.special(2, x=0.1848958333333, y=0.5564814814815, cpos=(0.27265625, 0.3402777777778))
            end_round(3)
        elif round == 37:
            end_round(17)
        elif round == 38:
            end_round(14)
        elif round == 39:
            wait(18)
            village1 = Monkey("village", 0.5940104166667, 0.5569444444444)
            village1.upgrade(["0-0-1", "0-0-2"])
            heli1.upgrade(["2-0-1", "2-0-2", "2-0-3"], cpos=(0.55234375, 0.399537037037))
            end_round()
        elif round == 40:
            ability(1, 3)
            end_round(5)
        elif round == 41:
            end_round(16)
        elif round == 42:
            wait(10)
            village2 = Monkey("village", 0.3450520833333, 0.8662037037037)
            village2.upgrade(["1-0-0", "2-0-0"])
            end_round()
        elif round == 43:
            ability(1, 1.75)
            wait(8)
            hero.special(2, x=0.15, y=0.437962962963, cpos=(0.2033854166667, 0.5643518518519))
            end_round()
        elif round == 44:
            wait(12)
            village2.upgrade(["2-0-1", "2-0-2"], cpos=(0.2471354166667, 0.4550925925926))
            alch1 = Monkey("alch", 0.35546875, 0.3902777777778)
            heli2 = Monkey("heli", 0.3440104166667, 0.2902777777778)
            end_round()
        elif round == 45:
            heli2.upgrade(["1-0-0", "2-0-0", "2-0-1", "2-0-2", "3-0-2"])
            end_round(3)
        elif round == 46:
            end_round(7)
        elif round == 47:
            ability(1)
            alch1.upgrade(["1-0-0", "2-0-0", "3-0-0"], cpos=(0.5596354166667, 0.4662037037037))
            end_round(8)
        elif round == 48:
            end_round(20)
        elif round == 49:
            ability(1, 5)
            wait(16)
            heli1.upgrade(["2-0-4"], cpos=(0.5513020833333, 0.7625))
            hero.special(1, cpos=(0.4440104166667, 0.9569444444444))
            hero.target("strong")
            end_round()
        elif round == 50:
            village1.upgrade(["0-1-2", "0-2-2"], cpos=(0.44921875, 0.7884259259259))
            change_autostart()
        elif round == 62:
            wait(2)
            heli2.upgrade(["4-0-2"], cpos=(0.5096354166667, 0.2726851851852))
            alch1.upgrade(["3-1-0", "3-2-0"], cpos=(0.4700520833333, 0.3810185185185))
        elif round == 76:
            ability(1)
        elif round == 78:
            ability(1, 3.5)
            ability(1, 25.5)
        elif round == 80:
            ability(3, 1)
            ability(1, 5)
        elif round == 81:
            ability(2, 2)
            heli2.upgrade(["5-0-2"], cpos=(0.5221354166667, 0.8736111111111))
        elif round == 82:
            wait(3)
            village1.upgrade(["0-3-2"], cpos=(0.4544270833333, 0.8180555555556))
        elif round == 89:
            ability(1, 2)
            ability(2, 5)
        elif round == 92:
            ability(3, 7)
            ability(1, 10)
        elif round == 93:
            ability(2, 1)
            wait(2)
            heli1.upgrade(["2-0-5"], cpos=(0.2684895833333, 0.5773148148148))
        elif round == 96:
            change_autostart()
            wait(20)
            village1.upgrade(["0-4-2"], cpos=(0.56171875, 0.7273148148148))
            end_round()
        elif round == 97:
            wait(15)
            ninja = Monkey("ninja", 0.5481770833333, 0.9217592592593)
            ninja.upgrade(["0-1-0", "0-2-0", "0-3-0"])
            change_autostart()
            end_round(2)
        elif round == 98:
            ability(3)
            ability(4, 2)
            ability(2, 3)
            ability(1, 4)
            ninja.upgrade(["0-4-0"])
        elif round == 99:
            ability(5, 2)
        elif round == 100:
            ability(3, 4)
            ability(4, 5)
            ability(1, 6)
            ability(2, 7)
