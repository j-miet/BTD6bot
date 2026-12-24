"""
[Resolution] 1920x1080
[Hero] Obyn
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-2
ice 4-1-0
glue 0-2-4

sniper 4-2-0

wizard 3-0-2
ninja 0-4-0
alch 4-2-0
druid 3-1-5
mermonkey 2-0-4

village 2-3-2
engineer 0-4-0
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
            dart1 = Monkey("dart", 0.29296875, 0.3791666666667)
            dart2 = Monkey("dart", 0.5908854166667, 0.3032407407407)
            dart3 = Monkey("dart", 0.4971354166667, 0.6106481481481)
            forward()
            wait(7)
            forward(1)
            dart1.upgrade(["0-0-1"])
            end_round()
        elif round == 7:
            wait(5.75)
            dart1.target("strong")
            wait(0.1)
            dart1.target("first")
            wait(3)
            dart1.target("strong")
            forward(1)
            dart4 = Monkey("dart", 0.37109375, 0.6069444444444)
            end_round()
        elif round == 8:
            end_round(12)
        elif round == 9:
            sniper1 = Monkey("sniper", 0.5325520833333, 0.3032407407407)
            sniper1.target("last")
            forward()
        elif round == 10:
            wait(1)
            forward(1)
            wait(14)
            sniper1.target("strong")
            end_round(5)
        elif round == 11:
            end_round(8)
        elif round == 12:
            hero = Hero(0.4408854166667, 0.6236111111111)
            end_round()
        elif round == 13:
            end_round(13)
        elif round == 14:
            sniper2 = Monkey("sniper", 0.83828125, 0.7180555555556)
            sniper2.target("strong")
            end_round(6)
        elif round == 15:
            ability(1, 4)
            wizard1 = Monkey("wizard", 0.45390625, 0.3828703703704)
            wait(1)
            sniper2.target("first")
            wait(3)
            sniper2.target("strong")
            end_round()
        elif round == 16:
            wizard1.upgrade(["1-0-0"])
            end_round(6)
        elif round == 17:
            end_round(4)
        elif round == 18:
            wizard1.upgrade(["2-0-0"])
            end_round(9)
        elif round == 19:
            ability(1)
            engi1 = Monkey("engineer", 0.3497395833333, 0.7032407407407)
            sniper2.target("first")
            end_round(3)
        elif round == 20:
            sniper1.upgrade(["1-0-0"])
            sniper2.target("strong")
            end_round(2)
        elif round == 21:
            ability(1, 1)
            wait(1)
            sniper2.target("first")
            wait(2)
            sniper2.target("strong")
            end_round(3)
        elif round == 22:
            ability(1)
            wait(1)
            sniper2.target("first")
            wait(2)
            sniper2.target("strong")
            end_round()
        elif round == 23:
            dart1.upgrade(["0-0-2"])
            end_round(5)
        elif round == 24:
            end_round(5)
        elif round == 25:
            ability(1)
            end_round(9)
        elif round == 26:
            ability(1, 4)
            end_round(4)
        elif round == 27:
            wizard1.upgrade(["3-0-0", "3-0-1", "3-0-2"])
            end_round()
        elif round == 28:
            change_autostart()
        elif round == 31:
            wait(1)
            click(0.42109375, 0.4634259259259)
            click(0.4950520833333, 0.5800925925926)
        elif round == 34:
            village1 = Monkey("village", 0.4330729166667, 0.4550925925926)
            village1.upgrade(["0-0-1"])
            druid_l = Monkey("druid", 0.34921875, 0.5606481481481)
        elif round == 35:
            change_autostart()
            druid_l.upgrade(["1-0-0", "2-0-0"])
            change_autostart()
            end_round(3)
        elif round == 37:
            ability(1)
            village1.upgrade(["0-0-2"])
            druid_r = Monkey("druid", 0.5309895833333, 0.475462962963)
            druid_r.upgrade(["1-0-0", "2-0-0"])
        elif round == 39:
            change_autostart()
            druid_l.upgrade(["3-0-0", "3-0-1"])
            druid1 = Monkey("druid", 0.4138020833333, 0.3828703703704)
            druid2 = Monkey("druid", 0.34921875, 0.4986111111111)
            forward(1)
            druid3 = Monkey("druid", 0.3830729166667, 0.4680555555556)
            end_round(7)
        elif round == 40:
            ability(1, 4.1)
            forward(1)
            end_round(4)
        elif round == 41:
            change_autostart()
            village2 = Monkey("village", 0.42265625, 0.549537037037)
            village2.upgrade(["0-0-1", "0-0-2"])
        elif round == 42:
            druid_r.upgrade(["3-0-0", "3-0-1", "3-0-2"])
        elif round == 43:
            ability(1)
            druid_l.upgrade(["3-0-2"])
        elif round == 44:
            village2.upgrade(["1-0-2", "2-0-2"])
            druid4 = Monkey("druid", 0.4716145833333, 0.5680555555556)
        elif round == 45:
            druid5 = Monkey("druid", 0.4705729166667, 0.5069444444444)
            druid6 = Monkey("druid", 0.48359375, 0.4476851851852)
            druid5.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3"])
        elif round == 46:
            druid4.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3"])
        elif round == 48:
            druid5.upgrade(["0-1-4"])
        elif round == 49:
            druid4.upgrade(["0-1-4"])
            druid6.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4"])
            druid3.upgrade(["0-0-1", "0-0-2"])
        elif round == 50:
            druid3.upgrade(["0-0-3", "0-1-3"])
            ability(1, 9.5)
            druid3.upgrade(["0-1-4"])
        elif round == 52:
            hero.special(1, 0.5596354166667, 0.6643518518519)
            ability(2)
        elif round == 53:
            druid2.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4"])
        elif round == 54:
            druid1.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3"])
        elif round == 55:
            druid1.upgrade(["0-1-4"])
        elif round == 58:
            alch1 = Monkey("alch", 0.5059895833333, 0.5208333333333)
            alch1.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-1-0", "4-2-0"])
        elif round == 59:
            alch2 = Monkey("alch", 0.3471354166667, 0.4421296296296)
            alch2.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
        elif round == 61:
            village1.upgrade(["0-1-2", "0-2-2"])
        elif round == 62:
            glue1 = Monkey("glue", 0.37734375, 0.3819444444444)
        elif round == 64:
            glue1.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3"])
            glue1.target("strong")
        elif round == 71:
            ability(2, xy=(0.5591145833333, 0.6476851851852), delay=1)
        elif round == 79:
            hero.special(1, 0.3143229166667, 0.6587962962963)
            wait(20.5)
            ability(2, xy=(0.5591145833333, 0.6476851851852), delay=1)
        elif round == 80:
            hero.special(1, 0.5611979166667, 0.6606481481481)
        elif round == 81:
            wait(8)
            move_cursor(0.3143229166667, 0.6587962962963)
            ability(1, 11)
            ability(2, 13.5, xy=(0.3143229166667, 0.6587962962963), delay=1)
        elif round == 82:
            ability(1, 13)
        elif round == 83:
            druid5.upgrade(["0-1-5"])
        elif round == 85:
            glue1.upgrade(["0-2-3", "0-2-4"])
            village1.upgrade(["0-3-2"])
        elif round == 86:
            ability(2, xy=(0.5596354166667, 0.6421296296296), delay=1)
        elif round == 88:
            engi1.upgrade(["0-1-0", "0-2-0", "0-3-0"])
        elif round == 90:
            ability(2, xy=(0.55859375, 0.6236111111111), delay=1)
        elif round == 92:
            engi1.upgrade(["0-4-0"])
        elif round == 93:
            ability(3, xy=(0.47734375, 0.4847222222222))
        elif round == 94:
            change_autostart()
            ability(3, 5, xy=(0.47734375, 0.4847222222222))
            ninja1 = Monkey("ninja", 0.3877604166667, 0.7087962962963)
            ninja1.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-4-0"])
            ice1 = Monkey("ice", 0.29296875, 0.4421296296296)
            ice1.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-1-0"])
            wait(10)
            change_autostart()
            end_round(2)
        elif round == 95:
            ability(3, 10, xy=(0.47734375, 0.4847222222222))
            ability(4, 12)
        elif round == 96:
            ability(2, xy=(0.5591145833333, 0.6199074074074), delay=1)
            sniper1.upgrade(["2-0-0", "3-0-0", "4-0-0", "4-1-0", "4-2-0"])
        elif round == 97:
            ability(3, 4, xy=(0.47734375, 0.4847222222222))
        elif round == 98:
            mermonkey = Monkey("mermonkey", 0.2861979166667, 0.6199074074074)
            mermonkey.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "1-0-4", "2-0-4"])
            mermonkey.special(1, 0.3278645833333, 0.6949074074074)
            hero.special(1, 0.3247395833333, 0.7189814814815)
        elif round == 99:
            ability(4, 2)
            ability(3, 3, xy=(0.47734375, 0.4847222222222))
        elif round == 100:
            ability(2)
            ability(1, 6)
