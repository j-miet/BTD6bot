"""
[Resolution] 1920x1080
[Hero] Psi
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-3-0
boomer 0-2-4
bomb 4-2-0
glue 2-2-4

sub 0-4-0
mortar 0-0-4

wizard 5-2-0
alch 4-2-1
druid 1-3-0

spike 3-0-2
village 2-0-2
engineer 0-3-2
_______________________________________
Quite a bit of rng, mostly on rounds 21, 35, 79 and 98. 79 specifically has annoying rng depending on how many BFBs path to middle instead of right.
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
            dart1 = Monkey("dart", 0.1559895833333, 0.6208333333333)
            dart1.target("strong")
            dart2 = Monkey("dart", 0.53515625, 0.1763888888889)
            dart2.target("last")
            dart3 = Monkey("dart", 0.4486979166667, 0.9023148148148)
            forward()
            click(0.5552083333333, 0.0935185185185, 23)
            dart3.upgrade(["0-1-0"])
            end_round()
        elif round == 7:
            wait(3)
            click(0.55546875, 0.0939814814815)
            dart4 = Monkey("dart", 0.1158854166667, 0.4569444444444)
            dart4.target("strong")
            end_round()
        elif round == 8:
            dart5 = Monkey("dart", 0.55859375, 0.9532407407407)
            dart5.target("strong")
            end_round()
        elif round == 9:
            end_round(9)
        elif round == 10:
            dart6 = Monkey("dart", 0.13671875, 0.6662037037037)
            dart7 = Monkey("dart", 0.41484375, 0.8921296296296)
            end_round()
        elif round == 11:
            end_round(8)
        elif round == 12:
            end_round(8)
        elif round == 13:
            dart1.upgrade(["0-1-0", "0-2-0"])
            dart3.upgrade(["0-2-0"])
            end_round(9)
        elif round == 14:
            dart1.upgrade(["0-3-0"])
            end_round()
        elif round == 15:
            end_round(12)
        elif round == 16:
            dart3.upgrade(["0-3-0"])
            end_round()
        elif round == 17:
            end_round(5)
        elif round == 18:
            end_round(11)
        elif round == 19:
            end_round(7)
        elif round == 20:
            end_round(4)
        elif round == 21:
            wait(7)
            hero = Hero(0.3627604166667, 0.250462962963)
            hero.target("strong")
            end_round()
        elif round == 22:
            glue1 = Monkey("glue", 0.7044270833333, 0.2430555555556)
            glue1.upgrade(["1-0-0", "1-1-0"])
            glue1.target("last")
            end_round()
        elif round == 23:
            end_round(6)
        elif round == 24:
            glue1.upgrade(["2-1-0"])
            end_round(3)
        elif round == 25:
            druid1 = Monkey("druid", 0.3236979166667, 0.125462962963)
            druid1.target("strong")
            end_round()
        elif round == 26:
            hero.target("first")
            wait(7)
            hero.target("strong")
            end_round()
        elif round == 27:
            hero.target("first")
            druid1.upgrade(["1-0-0"])
            end_round(14)
        elif round == 28:
            end_round(4)
        elif round == 29:
            spike1 = Monkey("spike", 0.3893229166667, 0.7587962962963)
            end_round(4)
        elif round == 30:
            spike1.upgrade(["0-0-1"])
            end_round(7)
        elif round == 31:
            spike1.upgrade(["0-0-2"])
            spike1.target("smart")
            end_round(8)
        elif round == 32:
            end_round(12)
        elif round == 33:
            spike2 = Monkey("spike", 0.17109375, 0.7625)
            end_round(10)
        elif round == 34:
            end_round(14)
        elif round == 35:
            hero.target("strong")
            wait(13)
            druid1.upgrade(["1-1-0", "1-2-0", "1-3-0"])
            end_round()
        elif round == 36:
            spike2.upgrade(["0-0-1", "0-0-2"])
            spike2.target("smart")
            end_round(7)
        elif round == 37:
            end_round(17)
        elif round == 38:
            village1 = Monkey("village", 0.2825520833333, 0.7467592592593)
            village1.upgrade(["0-0-1", "0-0-2"])
            spike1.upgrade(["1-0-2"])
            end_round(5)
        elif round == 39:
            village1.upgrade(["1-0-2"])
            alch1 = Monkey("alch", 0.35703125, 0.6060185185185)
            alch1.upgrade(["1-0-0", "2-0-0"])
            wait(8)
            druid1.target("last")
            end_round()
        elif round == 40:
            wait(6)
            druid1.target("strong")
            end_round()
        elif round == 41:
            spike2.upgrade(["1-0-2"])
            village1.upgrade(["2-0-2"])
            end_round(7)
        elif round == 42:
            alch1.upgrade(["3-0-0"])
            end_round(3)
        elif round == 43:
            alch2 = Monkey("alch", 0.18984375, 0.8939814814815)
            end_round(5)
        elif round == 44:
            alch2.upgrade(["1-0-0", "2-0-0", "3-0-0"])
            end_round(2)
        elif round == 45:
            spike1.upgrade(["2-0-2", "3-0-2"])
            end_round(5)
        elif round == 46:
            end_round(6)
        elif round == 47:
            spike2.upgrade(["2-0-2", "3-0-2"])
            end_round()
        elif round == 48:
            alch1.upgrade(["3-1-0", "3-2-0"])
            end_round(10)
        elif round == 49:
            glue1.target("strong")
            ability(1, 5.5)
            alch1.upgrade(["4-2-0"])
            wizard = Monkey("wizard", 0.29921875, 0.5958333333333)
            wizard.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
            wizard.special(1, 0.4393229166667, 0.7671296296296)
            end_round(3)
        elif round == 50:
            end_round(13)
        elif round == 51:
            village2 = Monkey("village", 0.44765625, 0.2310185185185)
            village2.upgrade(["0-0-1", "0-0-2"])
            engi = Monkey("engineer", 0.51640625, 0.1236111111111)
            engi.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1", "0-3-2"])
            engi.special(1, 0.3653645833333, 0.000462962963)
            end_round(2)
        elif round == 52:
            change_autostart()
        elif round == 58:
            wizard.upgrade(["4-2-0"])
            alch2.upgrade(["3-0-1"])
        elif round == 59:
            bomb1 = Monkey("bomb", 0.34765625, 0.7717592592593)
            bomb1.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
        elif round == 62:
            bomb1.upgrade(["4-2-0"])
            bomb2 = Monkey("bomb", 0.1684895833333, 0.6976851851852)
        elif round == 63:
            bomb2.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 65:
            bomb2.upgrade(["4-0-0", "4-1-0", "4-2-0"])
        elif round == 76:
            ability(1, 0.75)
        elif round == 78:
            ability(2, 3.5)
            ability(2, 26)
        elif round == 79:
            engi.special(1, 0.69765625, 0.0819444444444)
            ability(1, 11)
            ability(2, 20)
            ability(1, 27)
        elif round == 80:
            wizard.upgrade(["5-2-0"])
        elif round == 83:
            glue2 = Monkey("glue", 0.4268229166667, 0.1634259259259)
            glue2.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
            glue2.target("strong")
            village2.upgrade(["1-0-2", "2-0-2"])
            boomer1 = Monkey("boomer", 0.4877604166667, 0.0800925925926)
            boomer1.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
            boomer1.target("close")
        elif round == 84:
            boomer2 = Monkey("boomer", 0.3981770833333, 0.2097222222222)
            boomer2.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
            boomer2.target("close")
        elif round == 87:
            mortar = Monkey("mortar", 0.5565104166667, 0.3300925925926)
            mortar.upgrade(["0-0-1", "0-0-2", "0-0-3"])
            mortar.special(1, 0.7127604166667, 0.1949074074074)
        elif round == 89:
            mortar.upgrade(["0-0-4"])
        elif round == 90:
            mortar.special(1, 0.35390625, 0.2319444444444)
            engi.special(1, 0.3705729166667, 0.000462962963)
        elif round == 91:
            engi.special(1, 0.6528645833333, 0.0282407407407)
            mortar.special(1, 0.3684895833333, 0.0800925925926)
        elif round == 93:
            mortar.special(1, 0.7122395833333, 0.1986111111111)
            ninja = Monkey("ninja", 0.4143229166667, 0.2912037037037)
            ninja.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-4-0"])
        elif round == 94:
            ability(1, 14)
            ability(2, 18)
            alch3 = Monkey("alch", 0.2669270833333, 0.8162037037037)
            alch3.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3", "0-2-3"])
            alch3.target("strong")
        elif round == 96:
            mortar.special(1, 0.3658854166667, 0.0902777777778)
            ability(3, 4)
        elif round == 97:
            mortar.special(1, 0.3481770833333, 0.8162037037037)
            sub = Monkey("sub", 0.55390625, 0.5458333333333)
            sub.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-4-0"])
            ability(4, 14)
        elif round == 98:
            mortar.special(1, 0.3684895833333, 0.0615740740741)
            ability(3)
            sub2 = Monkey("sub", 0.5216145833333, 0.600462962963)
            sub2.upgrade(["0-1-0", "0-2-0", "0-3-0"])
            spike3 = Monkey("spike", 0.3893229166667, 0.1300925925926)
            spike3.target("close")
            ability(1, 14)
            ability(2, 19)
            spike3.upgrade(["1-0-0", "1-0-1", "1-0-2"])
        elif round == 99:
            ability(3, 2)
            ability(1, 3.5)
            sub2.upgrade(["0-4-0"])
        elif round == 100:
            wizard.special(1, 0.4341145833333, 0.7263888888889)
            ability(4, 3)
            ability(4, 13)
