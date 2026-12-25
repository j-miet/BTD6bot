"""
[Resolution] 1920x1080
[Hero] Rosalia
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
boomer 0-0-0

sniper 0-1-0
sub 2-0-3
boat 0-0-2
ace 2-0-5

alch 3-0-1
village 2-2-2

engineer 0-0-0
_______________________________________
*NOT WORKING*
Rosalia was reworked in Update 58, there was an undocumented range nerf which makes lead popping on round 28 impossible.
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
            boat = Monkey("boat", 0.3252604166667, 0.6263888888889)
            boat.target("strong")
            forward()
            wait(9)
            boat.target("first")
            sniper = Monkey("sniper", 0.1611979166667, 0.1393518518519)
            end_round()
        elif round == 7:
            wait(12)
            boat.target("strong")
            sniper.target("strong")
            end_round()
        elif round == 8:
            boomer1 = Monkey("boomer", 0.69140625, 0.3449074074074)
            boomer1.target("last")
            boomer1.special(1)
            boat.target("first")
            end_round()
        elif round == 9:
            wait(2)
            sniper.target("first")
            end_round(6)
        elif round == 10:
            sniper.target("strong")
            engineer1 = Monkey("engineer", 0.6184895833333, 0.5023148148148)
            end_round(7)
        elif round == 11:
            boomer2 = Monkey("boomer", 0.2434895833333, 0.3634259259259)
            end_round()
        elif round == 12:
            end_round(8)
        elif round == 13:
            sub = Monkey("sub", 0.43203125, 0.6393518518519)
            sub.upgrade(["1-0-0"])
            end_round(2)
        elif round == 14:
            engineer1.target("strong")
            end_round(12)
        elif round == 15:
            wait(4)
            sniper.target("first")
            wait(5)
            sniper.target("strong")
            end_round()
        elif round == 16:
            sub.upgrade(["2-0-0"])
            end_round(6)
        elif round == 17:
            end_round(5)
        elif round == 18:
            sub.upgrade(["2-0-1"])
            end_round(8)
        elif round == 19:
            end_round(6)
        elif round == 20:
            end_round(4)
        elif round == 21:
            sub.upgrade(["2-0-2"])
            end_round()
        elif round == 22:
            end_round(4)
        elif round == 23:
            boat.upgrade(["0-0-1"])
            end_round(6)
        elif round == 24:
            forward(1)
            boat.upgrade(["0-0-2"])
            forward(1)
            end_round(5)
        elif round == 25:
            end_round(9)
        elif round == 26:
            end_round(7)
        elif round == 27:
            hero = Hero(0.4486979166667, 0.3486111111111)
            wait(6)
            hero.special(1)
            hero.special(2, 0.5903645833333, 0.299537037037)
            end_round()
        elif round == 28:
            end_round(5)
        elif round == 29:
            wait(7)
            hero.special(2, 0.3778645833333, 0.2328703703704)
            end_round()
        elif round == 30:
            wait(6)
            hero.special(2, 0.30703125, 0.3958333333333)
            hero.special(1)
            end_round()
        elif round == 31:
            ability(1, 2.5)
            end_round(6)
        elif round == 32:
            end_round(12)
        elif round == 33:
            hero.special(2, 0.5903645833333, 0.299537037037)
            village1 = Monkey("village", 0.42265625, 0.4921296296296)
            village1.upgrade(["0-0-1", "0-0-2"])
            end_round(8)
        elif round == 34:
            sub.upgrade(["2-0-3"])
            hero.special(2, 0.4768229166667, 0.2773148148148)
            end_round(6)
        elif round == 35:
            wait(10)
            hero.special(2, 0.40703125, 0.3199074074074)
            hero.special(1)
            end_round(3)
        elif round == 36:
            village2 = Monkey("village", 0.48515625, 0.4921296296296)
            alch = Monkey("alch", 0.5049479166667, 0.6291666666667)
            alch.upgrade(["1-0-0", "2-0-0"])
            sniper.upgrade(["0-1-0"])
            hero.special(2, 0.30703125, 0.3958333333333)
            end_round(2)
        elif round == 37:
            wait(18)
            hero.special(1)
            end_round()
        elif round == 38:
            hero.special(1)
            alch.upgrade(["3-0-0", "3-0-1"])
            wait(6)
            hero.special(2, 0.5903645833333, 0.299537037037)
            hero.special(1)
            end_round(3)
        elif round == 39:
            village2.upgrade(["1-0-0", "2-0-0"])
            end_round(5)
        elif round == 40:
            ability(1, 0.75)
            end_round(5)
        elif round == 41:
            ace = Monkey("ace", 0.5190104166667, 0.400462962963)
            ace.upgrade(["0-0-1", "0-0-2"])
            ace.center(0.4221354166667, 0.999537037037)
            end_round(16)
        elif round == 42:
            ace.upgrade(["0-0-3", "1-0-3"])
            hero.special(2, 0.30703125, 0.3958333333333)
            end_round(3)
        elif round == 43:
            ability(2, 1)
            ace.upgrade(["2-0-3"])
            end_round(5)
        elif round == 44:
            village2.upgrade(["2-1-0", "2-2-0"])
            change_autostart()
            end_round()
        elif round == 48:
            change_autostart()
            end_round(22)
        elif round == 49:
            ability(2, 4)
            wait(15)
            hero.special(2, 0.38515625, 0.424537037037)
            hero.special(1)
            end_round(3)
        elif round == 50:
            end_round(15)
        elif round == 51:
            wait(7)
            hero.special(2, 0.5903645833333, 0.299537037037)
            hero.special(1)
            end_round(3)
        elif round == 52:
            ability(2, 5)
            end_round(6)
        elif round == 53:
            wait(15)
            hero.special(2, 0.3158854166667, 0.2671296296296)
            hero.target("strong")
            end_round()
        elif round == 54:
            ability(1, 1.5)
            wait(7)
            hero.special(2, 0.30703125, 0.3958333333333)
            hero.target("first")
            end_round(3)
        elif round == 55:
            ability(2)
            ace.upgrade(["2-0-4"])
            end_round(6)
        elif round == 56:
            change_autostart()
        elif round == 79:
            change_autostart()
            end_round(27)
        elif round == 80:
            ability(2, 7)
            wait(6)
            hero.special(2, 0.4877604166667, 0.2263888888889)
            end_round(3)
        elif round == 81:
            wait(15)
            hero.special(2, 0.5903645833333, 0.299537037037)
            end_round(3)
        elif round == 82:
            ability(1, 8)
            ability(2)
            end_round(10)
        elif round == 83:
            wait(19)
            hero.special(2, 0.3294270833333, 0.2856481481481)
            end_round(3)
        elif round == 84:
            ability(1, 4)
            wait(12)
            hero.special(2, 0.26171875, 0.4171296296296)
            end_round()
        elif round == 85:
            ability(3, 4.5)
            ability(2, 5.5)
            ability(1, 6.5)
            wait(10)
            hero.special(2, 0.2763020833333, 0.2226851851852)
            end_round(3)
        elif round == 86:
            wait(17)
            hero.special(2, 0.4908854166667, 0.2671296296296)
            end_round(3)
        elif round == 87:
            ability(3, 7)
            ability(2, 7.5)
            ability(1, 7.5)
            wait(8)
            hero.special(2, 0.61640625, 0.3541666666667)
            ace.center(0.6794270833333, 0.999537037037)
            end_round()
        elif round == 88:
            ace.upgrade(["2-0-5"])
            end_round(8)
        elif round == 89:
            change_autostart()
        elif round == 90:
            ace.center(0.4169270833333, 0.999537037037)
