"""
[Resolution] 1920x1080
[Hero] Etienne
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0
boomer 0-2-4
tack 0-0-0
glue 0-2-4
desperado 5-4-0

sniper 3-2-2
ace 2-0-3

wizard 1-0-5
alch 4-2-0
druid 3-0-2
mermonkey 0-1-4

village 3-0-2
engineer 4-0-2
_______________________________________
Round 50 is the round with most rng.
"""

from ._plan_imports import *


def play(data):
    BEGIN, END = menu_start.load(*data)
    round = BEGIN - 1
    map_start = time()
    while round < END + 1:
        round = Rounds.round_check(round, map_start, data[2])
        if round == BEGIN:
            desp1 = Monkey("desperado", 0.1997395833333, 0.5087962962963)
            desp2 = Monkey("desperado", 0.6705729166667, 0.5162037037037)
        elif round == 9:
            tack = Monkey("tack", 0.1986979166667, 0.3884259259259)
            dart1 = Monkey("dart", 0.6111979166667, 0.2513888888889)
        elif round == 10:
            desp2.target("strong")
            dart2 = Monkey("dart", 0.6466145833333, 0.249537037037)
        elif round == 13:
            hero = Hero(0.23984375, 0.5125)
        elif round == 15:
            sniper1 = Monkey("sniper", 0.6075520833333, 0.1958333333333)
            sniper1.target("strong")
        elif round == 16:
            sniper2 = Monkey("sniper", 0.1981770833333, 0.5662037037037)
            sniper2.target("strong")
        elif round == 18:
            engi = Monkey("engineer", 0.66953125, 0.3921296296296)
        elif round == 20:
            engi.upgrade(["1-0-0"])
        elif round == 21:
            sniper2.upgrade(["1-0-0"])
        elif round == 22:
            sniper1.upgrade(["1-0-0"])
        elif round == 25:
            engi.upgrade(["2-0-0"])
        elif round == 26:
            engi.upgrade(["3-0-0"])
        elif round == 28:
            engi.upgrade(["3-0-1", "3-0-2"])
        elif round == 30:
            sniper2.upgrade(["1-0-1", "1-0-2"])
        elif round == 32:
            sniper1.upgrade(["1-1-0", "1-2-0"])
        elif round == 34:
            druid = Monkey("druid", 0.2627604166667, 0.7458333333333)
            druid.upgrade(["1-0-0"])
            hero.target("first")
        elif round == 35:
            druid.upgrade(["2-0-0"])
        elif round == 36:
            desp1.upgrade(["0-1-0"])
            sniper2.upgrade(["2-0-2"])
        elif round == 38:
            sniper2.upgrade(["3-0-2"])
        elif round == 39:
            druid.upgrade(["3-0-0"])
        elif round == 42:
            engi.upgrade(["4-0-2"])
        elif round == 44:
            village1 = Monkey("village", 0.2861979166667, 0.5550925925926)
            village1.upgrade(["0-0-1", "0-0-2"])
        elif round == 45:
            village1.upgrade(["1-0-2", "2-0-2"])
            druid.upgrade(["3-0-1", "3-0-2"])
        elif round == 48:
            wizard = Monkey("wizard", 0.3549479166667, 0.3550925925926)
            wizard.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "1-0-4"])
        elif round == 49:
            alch1 = Monkey("alch", 0.35703125, 0.4162037037037)
            alch1.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 50:
            alch1.upgrade(["4-0-0"])
        elif round == 51:
            ace = Monkey("ace", 0.2966145833333, 0.4087962962963)
            ace.upgrade(["0-0-1", "0-0-2", "0-0-3"])
            ace.target("infinite")
        elif round == 52:
            ace.upgrade(["1-0-3", "2-0-3"])
        elif round == 53:
            alch1.upgrade(["4-1-0", "4-2-0"])
        elif round == 54:
            glue1 = Monkey("glue", 0.67265625, 0.6032407407407)
            glue1.target("strong")
        elif round == 55:
            glue1.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3"])
        elif round == 63:
            ability(2, 1)
        elif round == 73:
            wizard.upgrade(["1-0-5"])
            village1.upgrade(["3-0-2"])
            glue2 = Monkey("glue", 0.2393229166667, 0.3884259259259)
            glue2.target("strong")
        elif round == 75:
            glue2.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3"])
        elif round == 76:
            ability(2)
        elif round == 77:
            glue2.upgrade(["0-2-3", "0-2-4"])
        elif round == 78:
            boomer1 = Monkey("boomer", 0.2028645833333, 0.4476851851852)
            boomer1.target("strong")
            boomer1.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-3"])
        elif round == 79:
            boomer1.upgrade(["0-2-4"])
            village2 = Monkey("village", 0.61953125, 0.5106481481481)
            village2.upgrade(["0-0-1", "0-0-2", "1-0-2", "2-0-2", "3-0-2"])
        elif round == 81:
            glue1.upgrade(["0-1-4", "0-2-4"])
            boomer2 = Monkey("boomer", 0.63515625, 0.5958333333333)
            boomer2.target("strong")
        elif round == 82:
            boomer2.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
        elif round == 83:
            boomer3 = Monkey("boomer", 0.5924479166667, 0.5958333333333)
            boomer3.target("strong")
            boomer3.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
        elif round == 84:
            boomer4 = Monkey("boomer", 0.5684895833333, 0.5069444444444)
            boomer4.target("strong")
            boomer4.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
        elif round == 85:
            boomer5 = Monkey("boomer", 0.55390625, 0.5643518518519)
            boomer5.target("strong")
            boomer5.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
        elif round == 87:
            desp3 = Monkey("desperado", 0.3091145833333, 0.4828703703704)
        elif round == 88:
            desp3.upgrade(["4-0-0", "4-1-0", "4-2-0"])
        elif round == 94:
            desp3.upgrade(["5-2-0"])
            desp3.special(1)
        elif round == 95:
            boomer6 = Monkey("boomer", 0.3486979166667, 0.4865740740741)
            boomer6.target("strong")
            boomer6.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
        elif round == 97:
            mermonkey = Monkey("mermonkey", 0.61953125, 0.3976851851852)
            mermonkey.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4"])
        elif round == 98:
            desp1.upgrade(["0-2-0", "0-3-0"])
            ability(1, 7)
            desp1.upgrade(["1-3-0", "2-3-0", "2-4-0"])
        elif round == 99:
            mermonkey.special(1, 0.71328125, 0.349537037037)
            ability(2)
        elif round == 100:
            ability(1)
            ability(3, xy=(0.30703125, 0.4791666666667))
            ability(4, 2)
