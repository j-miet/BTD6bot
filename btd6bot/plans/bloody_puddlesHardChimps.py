"""
[Resolution] 1920x1080
[Hero] Gwen
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-2
boomer 2-0-4
tack 2-0-4
glue 0-2-4
ice 4-1-0

sniper 4-5-5
sub 2-0-3

wizard 3-0-2
ninja 1-0-4
alch 4-2-1

village 3-2-2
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
            sub1 = Monkey("sub", 0.5247395833333, 0.8643518518519)
            dart1 = Monkey("dart", 0.1830729166667, 0.6365740740741)
            dart1.target("last")
            forward()
            end_round(10)
        elif round == 7:
            dart2 = Monkey("dart", 0.2080729166667, 0.4699074074074)
            dart2.target("strong")
            dart1.target("first")
            end_round(12)
        elif round == 8:
            sub2 = Monkey("sub", 0.6236979166667, 0.1791666666667)
            end_round()
        elif round == 9:
            end_round(9)
        elif round == 10:
            wait(10)
            forward(1)
            sniper1 = Monkey("sniper", 0.3653645833333, 0.1810185185185)
            forward(1)
            end_round(7)
        elif round == 11:
            forward(1)
            dart3 = Monkey("dart", 0.48203125, 0.525462962963)
            forward(1)
            wait(5)
            sniper1.target("strong")
            end_round()
        elif round == 12:
            end_round(9)
        elif round == 13:
            sniper2 = Monkey("sniper", 0.3653645833333, 0.1282407407407)
            sniper2.target("strong")
            end_round(8)
        elif round == 14:
            wait(12)
            sniper3 = Monkey("sniper", 0.1619791666667, 0.0268518518519, placement_check=False)
            sniper3.target("strong", cpos=(0.1294270833333, 0.0606481481481))
            end_round()
        elif round == 15:
            sub2.upgrade(["1-0-0"])
            end_round(9)
        elif round == 16:
            wait(8)
            sniper2.target("first")
            end_round()
        elif round == 17:
            sub2.upgrade(["2-0-0"])
            wait(4)
            sniper2.target("strong")
            end_round()
        elif round == 18:
            sub2.upgrade(["2-0-1"])
            end_round()
        elif round == 19:
            end_round(8)
        elif round == 20:
            dart4 = Monkey("dart", 0.68046875, 0.8013888888889)
            dart5 = Monkey("dart", 0.6533854166667, 0.5310185185185)
            end_round()
        elif round == 21:
            sniper1.upgrade(["1-0-0"])
            end_round()
        elif round == 22:
            dart6 = Monkey("dart", 0.3606770833333, 0.6976851851852)
            dart6.target("strong")
            dart3.target("strong")
            sniper2.target("first")
            end_round()
        elif round == 23:
            sniper2.upgrade(["0-1-0"])
            end_round(4)
        elif round == 24:
            sniper2.target("strong")
            end_round(5)
        elif round == 25:
            end_round(10)
        elif round == 26:
            end_round(7)
        elif round == 27:
            sub2.upgrade(["2-0-2"])
            end_round(7)
        elif round == 28:
            hero = Hero(0.3731770833333, 0.2365740740741)
            end_round()
        elif round == 29:
            end_round(7)
        elif round == 30:
            end_round(7)
        elif round == 31:
            ability(1, 2.5)
            end_round(6)
        elif round == 32:
            dart4.upgrade(["0-0-1", "0-0-2"])
            end_round(9)
        elif round == 33:
            wizard1 = Monkey("wizard", 0.27734375, 0.4143518518519)
            wizard1.upgrade(["1-0-0", "2-0-0"])
            end_round(7)
        elif round == 34:
            wizard1.upgrade(["3-0-0"])
            end_round(3)
        elif round == 35:
            wizard1.upgrade(["3-0-1", "3-0-2"])
            wait(7)
            sub2.target("close")
            end_round()
        elif round == 36:
            wait(9)
            sub2.target("first")
            sub2.upgrade(["2-0-3"])
            sniper3.upgrade(["1-0-0"])
            end_round()
        elif round == 37:
            end_round(17)
        elif round == 38:
            hero.special(1, 0.3122395833333, 0.3708333333333)
            end_round(12)
        elif round == 39:
            wait(8)
            alch1 = Monkey("alch", 0.6106770833333, 0.2328703703704)
            glue1 = Monkey("glue", 0.2690104166667, 0.3569444444444)
            glue1.upgrade(["1-0-0", "1-1-0"])
            glue2 = Monkey("glue", 0.2434895833333, 0.4893518518519)
            glue2.upgrade(["1-0-0", "1-1-0"])
            alch1.upgrade(["1-0-0", "2-0-0", "3-0-0"])
            end_round()
        elif round == 40:
            ability(1)
            wait(5)
            end_round()
        elif round == 41:
            village1 = Monkey("village", 0.3190104166667, 0.2041666666667)
            village1.upgrade(["0-0-1", "0-0-2"])
            sniper2.upgrade(["0-2-0", "0-2-1"])
            sniper2.target("first")
            end_round()
        elif round == 42:
            change_autostart()
            sniper2.upgrade(["0-2-2"])
        elif round == 44:
            hero.special(1, 0.4028645833333, 0.2050925925926)
            sniper2.upgrade(["0-3-2"])
            alch2 = Monkey("alch", 0.3669270833333, 0.0763888888889)
        elif round == 45:
            alch2.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-0-1"])
        elif round == 46:
            sniper1.upgrade(["1-0-1", "1-0-2"])
        elif round == 48:
            sniper1.upgrade(["1-0-3", "2-0-3"])
        elif round == 49:
            village1.upgrade(["1-0-2", "2-0-2"])
        elif round == 52:
            sniper2.upgrade(["0-4-2"])
            glue1.target("strong")
            glue2.target("strong")
        elif round == 60:
            ability(2, 3.75)
        elif round == 61:
            sniper2.upgrade(["0-5-2"])
            sniper2.target("first")
        elif round == 63:
            sniper1.upgrade(["2-0-4"])
        elif round == 64:
            sniper1.target("first")
        elif round == 65:
            click(0.4669270833333, 0.6458333333333)
            click(0.5252604166667, 0.7180555555556)
            wait(1)
            click(0.3763020833333, 0.4162037037037)
            click(0.4263020833333, 0.5402777777778)
            village2 = Monkey("village", 0.3934895833333, 0.3106481481481)
        elif round == 66:
            village2.upgrade(["0-0-1", "0-0-2"])
            sniper3 = Monkey("sniper", 0.4283854166667, 0.1291666666667)
        elif round == 67:
            sniper3.upgrade(["0-1-0", "0-2-0"])
        elif round == 68:
            sniper3.upgrade(["1-2-0", "2-2-0"])
        elif round == 69:
            sniper3.upgrade(["3-2-0"])
            sniper3.target("strong")
        elif round == 73:
            sniper3.upgrade(["4-2-0"])
            alch3 = Monkey("alch", 0.43359375, 0.0773148148148)
        elif round == 74:
            alch3.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-0-1"])
            sniper4 = Monkey("sniper", 0.43359375, 0.1810185185185)
        elif round == 75:
            sniper4.upgrade(["0-0-1", "0-0-2", "0-1-2", "0-2-2"])
        elif round == 77:
            sniper4.upgrade(["0-3-2"])
            alch4 = Monkey("alch", 0.4658854166667, 0.1958333333333)
            alch4.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
        elif round == 81:
            sniper1.upgrade(["2-0-5"])
            sniper5 = Monkey("sniper", 0.4575520833333, 0.2476851851852)
        elif round == 82:
            sniper5.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1", "0-3-2"])
            alch4.upgrade(["4-2-0"])
        elif round == 83:
            sniper6 = Monkey("sniper", 0.4299479166667, 0.3587962962963)
            sniper6.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1", "0-3-2"])
            alch5 = Monkey("alch", 0.4018229166667, 0.3875)
        elif round == 84:
            alch5.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
            glue3 = Monkey("glue", 0.3028645833333, 0.2736111111111)
            ice1 = Monkey("ice", 0.3481770833333, 0.2773148148148)
            tack1 = Monkey("tack", 0.32421875, 0.3152777777778)
        elif round == 85:
            tack2 = Monkey("tack", 0.3377604166667, 0.3634259259259)
            sniper7 = Monkey("sniper", 0.36796875, 0.3865740740741)
            sniper7.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1", "0-3-2"])
            alch5.upgrade(["4-2-0"])
        elif round == 86:
            glue3.target("strong")
            glue3.upgrade(["0-0-1", "0-0-2", "0-1-2", "0-2-2"])
        elif round == 87:
            glue3.upgrade(["0-2-3"])
        elif round == 88:
            glue3.upgrade(["0-2-4"])
        elif round == 89:
            village2.upgrade(["0-1-2", "0-2-2"])
        elif round == 91:
            boomer1 = Monkey("boomer", 0.2705729166667, 0.1810185185185)
            boomer1.target("strong")
            boomer1.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "1-0-4", "2-0-4"])
        elif round == 92:
            boomer2 = Monkey("boomer", 0.2236979166667, 0.275462962963)
            boomer2.target("strong")
            boomer2.upgrade(["0-0-1", "0-0-2", "0-0-3", "1-0-3", "2-0-3"])
        elif round == 93:
            ability(2, 2.5)
            boomer2.upgrade(["2-0-4"])
        elif round == 94:
            ice1.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-1-0"])
        elif round == 95:
            village1.upgrade(["3-0-2"])
            ability(2, 12)
        elif round == 96:
            glue4 = Monkey("glue", 0.5705729166667, 0.6458333333333)
            glue4.target("strong")
            glue4.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3", "0-2-3"])
            boomer3 = Monkey("boomer", 0.21015625, 0.2180555555556)
            boomer3.target("strong")
            boomer3.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "1-0-4", "2-0-4"])
        elif round == 97:
            tack1.upgrade(["1-0-0", "2-0-0", "2-0-1", "2-0-2", "2-0-3", "2-0-4"])
            tack2.upgrade(["1-0-0", "2-0-0", "2-0-1", "2-0-2"])
        elif round == 98:
            tack2.upgrade(["2-0-3", "2-0-4"])
            ninja = Monkey("ninja", 0.2403645833333, 0.3884259259259)
            ninja.upgrade(["1-0-0", "1-0-1", "1-0-2", "1-0-3", "1-0-4"])
        elif round == 99:
            alch6 = Monkey("alch", 0.3361979166667, 0.4236111111111)
        elif round == 100:
            alch6.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
            ability(2, 7.5)
