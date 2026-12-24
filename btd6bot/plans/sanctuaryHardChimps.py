"""
[Resolution] 1920x1080
[Hero] Churchill
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
boomer 0-2-4
glue 5-2-0
desperado 0-1-0

sniper 1-1-0
sub 2-0-3
mortar 0-2-4

alch 4-2-0

spike 1-0-5
village 4-2-0
engineer 0-0-0
_______________________________________
Plan has not been adjusted for x-x-4 boomerangs price increase which will delay late game round transitions a bit.
Still works, though.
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
            desp1 = Monkey("desperado", 0.5361979166667, 0.2550925925926)
            desp2 = Monkey("desperado", 0.16640625, 0.3699074074074)
            forward()
            wait(9)
            desp2.target("strong", cpos=(0.23359375, 0.4208333333333))
            end_round()
        elif round == 7:
            wait(11)
            desp2.target("first", cpos=(0.3205729166667, 0.4199074074074))
            end_round()
        elif round == 8:
            sniper1 = Monkey("sniper", 0.71640625, 0.8476851851852)
            sniper1.target("strong")
            end_round(5)
        elif round == 9:
            end_round(8)
        elif round == 10:
            engi = Monkey("engineer", 0.6486979166667, 0.399537037037)
            engi.target("strong")
            end_round(13)
        elif round == 11:
            end_round(8)
        elif round == 12:
            wait(7)
            sub = Monkey("sub", 0.4856770833333, 0.1773148148148)
            sub.upgrade(["1-0-0"])
            end_round()
        elif round == 13:
            end_round(13)
        elif round == 14:
            wait(10)
            sub.upgrade(["2-0-0"], cpos=(0.48984375, 0.1625))
            end_round()
        elif round == 15:
            wait(2)
            sniper1.target("first", cpos=(0.76171875, 0.8717592592593))
            wait(7)
            sniper1.target("strong")
            end_round()
        elif round == 16:
            wait(8)
            sub.upgrade(["2-0-1"], cpos=(0.49296875, 0.1736111111111))
            end_round()
        elif round == 17:
            end_round(4)
        elif round == 18:
            end_round(12)
        elif round == 19:
            wait(8)
            sniper1.target("first", cpos=(0.6481770833333, 0.7939814814815))
            end_round()
        elif round == 20:
            wait(3)
            sub.upgrade(["2-0-2"], cpos=(0.4908854166667, 0.1717592592593))
            end_round()
        elif round == 21:
            wait(7)
            sniper1.upgrade(["1-0-0"], cpos=(0.75859375, 0.8680555555556))
            sniper1.target("strong")
            end_round()
        elif round == 22:
            end_round(5)
        elif round == 23:
            wait(4)
            desp1.upgrade(["0-1-0"], cpos=(0.3919270833333, 0.2569444444444))
            boomer = Monkey("boomer", 0.2763020833333, 0.4263888888889)
            boomer.target("last")
            boomer.special(1)
            end_round()
        elif round == 24:
            end_round(4)
        elif round == 25:
            end_round(9)
        elif round == 26:
            wait(7)
            sniper1.target("first", cpos=(0.7190104166667, 0.8486111111111))
            end_round()
        elif round == 27:
            wait(14)
            sniper1.target("strong", cpos=(0.7190104166667, 0.8486111111111))
            end_round()
        elif round == 28:
            end_round(5)
        elif round == 29:
            wait(7)
            hero = Hero(0.4924479166667, 0.2523148148148)
            end_round()
        elif round == 30:
            end_round(7)
        elif round == 31:
            end_round(7)
        elif round == 32:
            sub.upgrade(["2-0-3"], cpos=(0.48515625, 0.1726851851852))
            sniper1.upgrade(["1-1-0"], cpos=(0.72265625, 0.8356481481481))
            end_round(4)
        elif round == 33:
            end_round(10)
        elif round == 34:
            wait(14)
            click(0.4091145833333, 0.274537037037)
            wait(1)
            click(0.7549479166667, 0.6300925925926)
            click(0.5002604166667, 0.500462962963)
            end_round()
        elif round == 35:
            end_round(13)
        elif round == 36:
            wait(9)
            alch = Monkey("alch", 0.4674479166667, 0.0652777777778)
            alch.upgrade(["1-0-0", "2-0-0"])
            end_round()
        elif round == 37:
            end_round(17)
        elif round == 38:
            wait(2)
            village = Monkey("village", 0.43828125, 0.1467592592593)
            village.upgrade(["1-0-0", "2-0-0", "3-0-0"])
            end_round(5)
        elif round == 39:
            wait(14)
            alch.upgrade(["3-0-0"], cpos=(0.38828125, 0.0412037037037))
            end_round()
        elif round == 40:
            ability(1)
            wait(3)
            alch.upgrade(["3-1-0", "3-2-0"], cpos=(0.4674479166667, 0.0578703703704))
            end_round()
        elif round == 41:
            end_round(17)
        elif round == 42:
            village.upgrade(["4-0-0"], cpos=(0.4372395833333, 0.1486111111111))
            end_round(3)
        elif round == 43:
            wait(1)
            glue = Monkey("glue", 0.41640625, 0.2189814814815)
            glue.upgrade(["1-0-0", "2-0-0", "2-1-0"])
            end_round(1)
        elif round == 44:
            glue.upgrade(["3-1-0"], cpos=(0.4955729166667, 0.2337962962963))
            end_round(3)
        elif round == 45:
            end_round(20)
        elif round == 46:
            end_round(5)
        elif round == 47:
            end_round(10)
        elif round == 48:
            wait(2)
            glue.upgrade(["4-1-0", "4-2-0"], cpos=(0.50234375, 0.2467592592593))
            end_round(6)
        elif round == 49:
            wait(18)
            sub.target("strong", cpos=(0.5643229166667, 0.1467592592593))
            change_autostart()
            end_round()
        elif round == 57:
            ability(1, 1)
        elif round == 59:
            wait(1)
            glue.upgrade(["5-2-0"], cpos=(0.4221354166667, 0.2134259259259))
        elif round == 65:
            wait(2)
            village2 = Monkey("village", 0.45859375, 0.9449074074074)
            village2.upgrade(["0-0-1", "0-0-2"])
            spike = Monkey("spike", 0.4856770833333, 0.8597222222222)
            spike.upgrade(["0-0-1", "0-0-2", "0-0-3", "1-0-3"])
            spike.target("automatic")
            alch2 = Monkey("alch", 0.5106770833333, 0.9319444444444)
            alch2.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 68:
            wait(1)
            alch2.upgrade(["4-0-0"], cpos=(0.4361979166667, 0.9310185185185))
        elif round == 69:
            wait(1)
            spike.upgrade(["1-0-4"])
        elif round == 71:
            wait(1)
            village.upgrade(["4-1-0", "4-2-0"], cpos=(0.36171875, 0.150462962963))
        elif round == 82:
            wait(2)
            spike.upgrade(["1-0-5"], cpos=(0.3986979166667, 0.8412037037037))
            ability(1)
            ability(2)
            village2.upgrade(["1-0-2", "2-0-2"], cpos=(0.37265625, 0.9291666666667))
            wait(5)
            ability(1)
        elif round == 83:
            wait(2)
            alch.upgrade(["4-2-0"], cpos=(0.3934895833333, 0.049537037037))
        elif round == 84:
            wait(1)
            boomer2 = Monkey("boomer", 0.3799479166667, 0.2291666666667)
            forward()
            boomer2.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
            boomer2.target("strong")
            boomer.target("strong")
            boomer.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"], cpos=(0.1299479166667, 0.2106481481481))
            forward()
        elif round == 87:
            wait(1)
            boomer3 = Monkey("boomer", 0.70703125, 0.399537037037)
            boomer3.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
            boomer3.target("strong")
        elif round == 91:
            wait(1)
            mortar = Monkey("mortar", 0.25390625, 0.7791666666667)
            mortar.special(1, 0.4393229166667, 0.3699074074074)
            mortar.upgrade(["0-0-1", "0-0-2", "0-0-3"])
        elif round == 92:
            wait(1)
            mortar.upgrade(["0-0-4", "0-1-4", "0-2-4"], cpos=(0.21640625, 0.8125))
        elif round == 93:
            wait(1)
            boomer4 = Monkey("boomer", 0.10078125, 0.3291666666667)
            boomer4.target("strong")
            boomer4.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
        elif round == 94:
            wait(1)
            boomer5 = Monkey("boomer", 0.7684895833333, 0.2125)
            boomer5.target("strong")
            boomer5.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
        elif round == 95:
            wait(1)
            boomer6 = Monkey("boomer", 0.3361979166667, 0.4884259259259)
            boomer6.target("strong")
            boomer6.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
        elif round == 96:
            wait(1)
            boomer7 = Monkey("boomer", 0.6486979166667, 0.5106481481481)
            boomer7.target("strong")
            boomer7.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
        elif round == 97:
            wait(1)
            boomer8 = Monkey("boomer", 0.58203125, 0.5032407407407)
            boomer8.target("strong")
            boomer8.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
        elif round == END:
            ability(2, 2)
            ability(1, 3)
