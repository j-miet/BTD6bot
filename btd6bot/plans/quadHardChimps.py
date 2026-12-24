"""
[Resolution] 1920x1080
[Hero] Sauda
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0
boomer 0-2-4
tack 2-0-5
ice 4-1-1
glue 0-2-4

sniper 1-1-0
heli 0-2-3

wizard 0-3-2
alch 4-2-0
druid 0-1-2

spike 4-0-2
village 3-0-2
engineer 3-3-2
_______________________________________
Update 58: might still work, but seems to consistently fail at 98.
"""

from ._plan_imports import *


def play(data):
    BEGIN, END = menu_start.load(*data)
    round = BEGIN - 1
    map_start = time()
    while round < END + 1:
        round = Rounds.round_check(round, map_start, data[2])
        if round == BEGIN:
            dart_left = Monkey("dart", 0.2091145833333, 0.5189814814815)
            dart_right = Monkey("dart", 0.66796875, 0.5263888888889)
            dart_top = Monkey("dart", 0.4075520833333, 0.2375)
        elif round == 7:
            dart_right.target("strong")
        elif round == 8:
            dart_right.target("first")
            dart_bot = Monkey("dart", 0.4356770833333, 0.7791666666667)
        elif round == 9:
            dart_left.target("strong")
            sniper_tl = Monkey("sniper", 0.2888020833333, 0.2800925925926)
            sniper_tl.target("strong")
            dart_left.target("first")
        elif round == 12:
            hero = Hero(0.46171875, 0.2356481481481)
        elif round == 14:
            engi = Monkey("engineer", 0.2263020833333, 0.5708333333333)
        elif round == 15:
            sniper_br = Monkey("sniper", 0.59921875, 0.7310185185185)
            sniper_br.target("strong")
        elif round == 17:
            engi.upgrade(["1-0-0"])
        elif round == 19:
            sniper_tl.upgrade(["1-0-0"])
        elif round == 20:
            sniper_br.upgrade(["1-0-0"])
        elif round == 23:
            spike_bl = Monkey("spike", 0.1924479166667, 0.7606481481481)
        elif round == 27:
            engi.upgrade(["2-0-0", "3-0-0"])
        elif round == 28:
            engi.upgrade(["3-0-1", "3-0-2"])
        elif round == 32:
            village_tr = Monkey("village", 0.5236979166667, 0.1625)
        elif round == 34:
            village_tr.upgrade(["0-0-1", "0-0-2"])
            wizard_tr = Monkey("wizard", 0.48828125, 0.2810185185185)
            wizard_tr.upgrade(["0-1-0"])
        elif round == 35:
            sniper_br.target("first")
        elif round == 36:
            wizard_tr.upgrade(["0-2-0", "0-2-1"])
            wizard_tr.upgrade(["0-2-2"])
            sniper_br.target("strong")
        elif round == 37:
            village_tr.upgrade(["1-0-2", "2-0-2"])
        elif round == 38:
            ability(1, 5)
        elif round == 39:
            wizard_tr.upgrade(["0-3-2"])
        elif round == 40:
            ability(1, 2.25)
        elif round == 41:
            sniper_tl.upgrade(["1-1-0"])
            sniper_tl.special(1)
            spike_bl.upgrade(["1-0-0", "1-0-1", "1-0-2"])
            spike_bl.target("smart")
        elif round == 43:
            village_bl = Monkey("village", 0.2580729166667, 0.7319444444444)
            village_bl.upgrade(["0-0-1", "0-0-2"])
            wizard_bl = Monkey("wizard", 0.3299479166667, 0.6828703703704)
            wizard_bl.upgrade(["0-1-0"])
        elif round == 44:
            wizard_bl.upgrade(["0-2-0"])
        elif round == 46:
            wizard_bl.upgrade(["0-3-0", "0-3-1", "0-3-2"])
        elif round == 48:
            village_bl.upgrade(["1-0-0", "2-0-0"])
            alch_bl = Monkey("alch", 0.18203125, 0.8217592592593)
            alch_bl.upgrade(["1-0-0", "2-0-0", "3-0-0"])
            spike_bl.target("close")
        elif round == 49:
            spike_tr = Monkey("spike", 0.55390625, 0.2319444444444)
            spike_tr.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-0-1", "3-0-2"])
            spike_tr.target("smart")
        elif round == 50:
            alch_tr = Monkey("alch", 0.5716145833333, 0.1726851851852)
            alch_tr.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 51:
            spike_bl.upgrade(["2-0-2"])
        elif round == 52:
            spike_bl.upgrade(["3-0-2"])
        elif round == 54:
            click(0.4330729166667, 0.0393518518519)
            click(0.4934895833333, 0.2958333333333)
            tack_top = Monkey("tack", 0.43828125, 0.1902777777778)
            tack_top.upgrade(["0-0-1", "0-0-2", "0-0-3"])
        elif round == 55:
            tack_top.upgrade(["0-0-4", "1-0-4", "2-0-4"])
        elif round == 60:
            ability(1, 8)
        elif round == 62:
            spike_bl.upgrade(["4-0-2"])
        elif round == 64:
            hero.target("close")
            wizard_tr.target("close")
        elif round == 68:
            spike_tr.upgrade(["4-0-2"])
        elif round == 69:
            tack_b1 = Monkey("tack", 0.3528645833333, 0.8532407407407)
            tack_b1.upgrade(["0-0-1", "0-0-2", "0-0-3"])
        elif round == 71:
            tack_b1.upgrade(["0-0-4", "1-0-4", "2-0-4"])
            tack_b2 = Monkey("tack", 0.3299479166667, 0.8143518518519)
        elif round == 73:
            tack_b2.upgrade(["0-0-1", "0-0-2", "0-0-3"])
        elif round == 74:
            tack_b2.upgrade(["0-0-4", "1-0-4", "2-0-4"])
        elif round == 75:
            alch_b1 = Monkey("alch", 0.3278645833333, 0.9069444444444)
            alch_b1.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
            alch_b2 = Monkey("alch", 0.30703125, 0.8532407407407)
        elif round == 77:
            alch_b2.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
        elif round == 78:
            glue_top = Monkey("glue", 0.49140625, 0.1069444444444)
            glue_top.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3"])
            glue_top.target("strong")
        elif round == 79:
            glue_top.upgrade(["0-1-4"])
            village_bl.upgrade(["3-0-2"])
            village_tr.upgrade(["3-0-2"])
        elif round == 80:
            click(0.43671875, 0.8865740740741)
            click(0.4919270833333, 0.8615740740741)
            ice_bot = Monkey("ice", 0.38984375, 0.7717592592593)
        elif round == 81:
            ice_bot.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-1-0"])
        elif round == 82:
            glue_bot = Monkey("glue", 0.3690104166667, 0.7310185185185)
            glue_bot.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4"])
            glue_bot.target("strong")
        elif round == 83:
            glue_bot.upgrade(["0-1-4"])
        elif round == 84:
            boomer_top = Monkey("boomer", 0.5231770833333, 0.0791666666667)
            boomer_top.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
            boomer_top.target("strong")
            boomer_bot = Monkey("boomer", 0.2549479166667, 0.9384259259259)
            boomer_bot.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4"])
            boomer_bot.target("strong")
        elif round == 85:
            boomer_bot.upgrade(["0-1-4", "0-2-4"])
            boomer_bot2 = Monkey("boomer", 0.25078125, 0.8773148148148)
            boomer_bot2.upgrade(["0-0-1", "0-0-2", "0-0-3"])
            boomer_bot2.target("strong")
        elif round == 86:
            boomer_bot2.upgrade(["0-0-4", "0-1-4", "0-2-4"])
        elif round == 87:
            engi2 = Monkey("engineer", 0.3872395833333, 0.6791666666667)
            engi2.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1"])
            engi2.special(1, 0.4361979166667, 0.9532407407407)
        elif round == 88:
            engi3 = Monkey("engineer", 0.5580729166667, 0.0319444444444)
            engi3.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1"])
            engi3.special(1, 0.3768229166667, 0.0458333333333)
        elif round == 89:
            sauda_alch = Monkey("alch", 0.4393229166667, 0.2810185185185)
            sauda_alch.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
        elif round == 91:
            alch_top = Monkey("alch", 0.3815104166667, 0.1143518518519)
            alch_top.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
        elif round == 92:
            boomer_top2 = Monkey("boomer", 0.58671875, 0.2837962962963)
            boomer_top2.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
            boomer_top2.target("strong")
        elif round == 96:
            tack_top.upgrade(["2-0-5"])
        elif round == 97:
            heli = Monkey("heli", 0.2888020833333, 0.5828703703704)
            heli.special(1, 0.30859375, 0.7115740740741)
            ice_top = Monkey("ice", 0.47265625, 0.3347222222222)
        elif round == 98:
            ability(1, 8)
            ability(2, 10)
            heli.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3", "0-2-3"])
            ice_top.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-0-1"])
            alch_top.upgrade(["4-2-0"])
        elif round == 99:
            druid = Monkey("druid", 0.5153645833333, 0.3708333333333)
            druid.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3"])
        elif round == 100:
            druid2 = Monkey("druid", 0.3809895833333, 0.2800925925926)
            druid2.upgrade(["0-0-1", "0-0-2", "0-1-2"])
            heli.special(1, 0.6059895833333, 0.3532407407407)
            ability(1, 5)
