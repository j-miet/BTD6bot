"""
[Resolution] 1920x1080
[Hero] Sauda
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 5-2-2
boomer 0-2-4
tack 2-0-4
glue 2-2-4
ice 5-2-0

wizard 0-3-2
alch 3-2-1

spike 4-2-2
village 3-2-2
engineer 1-3-2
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
            dart1 = Monkey("dart", 0.15078125, 0.7578703703704)
            dart2 = Monkey("dart", 0.4153645833333, 0.8800925925926)
            dart3 = Monkey("dart", 0.69453125, 0.9736111111111)
        elif round == 7:
            change_autostart()
            wait(8.5)
            click(0.5653645833333, 0.3430555555556)
            dart4 = Monkey("dart", 0.8059895833333, 0.4763888888889)
            dart3.target("strong")
            dart1.upgrade(["0-1-0"])
            end_round()
        elif round == 8:
            dart5 = Monkey("dart", 0.4153645833333, 0.8273148148148)
            end_round()
        elif round == 9:
            end_round(9)
        elif round == 10:
            wait(14)
            click(0.3059895833333, 0.3421296296296)
            engi1 = Monkey("engineer", 0.1143229166667, 0.7532407407407)
            end_round(3)
        elif round == 11:
            end_round(9)
        elif round == 12:
            end_round(9)
        elif round == 13:
            hero = Hero(0.75078125, 0.3143518518519)
            dart4.target("strong")
            dart2.upgrade(["0-1-0"])
            dart2.target("strong")
            end_round()
        elif round == 14:
            dart2.upgrade(["0-2-0"])
            end_round()
        elif round == 15:
            wait(4)
            click(0.5653645833333, 0.3430555555556)
            click(0.3059895833333, 0.3421296296296)
            end_round(5)
        elif round == 16:
            dart2.upgrade(["0-3-0"])
            end_round(2)
        elif round == 17:
            end_round(5)
        elif round == 18:
            end_round(12)
        elif round == 19:
            engi1.upgrade(["1-0-0"])
            glue1 = Monkey("glue", 0.8122395833333, 0.8699074074074)
            glue1.upgrade(["0-1-0"])
            glue1.target("strong")
            end_round()
        elif round == 20:
            end_round(6)
        elif round == 21:
            glue1.upgrade(["1-1-0"])
            end_round(7)
        elif round == 22:
            glue1.upgrade(["2-1-0"])
            glue2 = Monkey("glue", 0.18515625, 0.8773148148148)
            glue2.target("strong")
            end_round()
        elif round == 23:
            glue2.upgrade(["0-1-0"])
            end_round(5)
        elif round == 24:
            click(0.3059895833333, 0.3421296296296)
            end_round(5)
        elif round == 25:
            glue2.upgrade(["1-1-0"])
            tack1 = Monkey("tack", 0.46953125, 0.8717592592593)
            tack1.upgrade(["0-0-1"])
            end_round(2)
        elif round == 26:
            glue2.upgrade(["2-1-0"])
            end_round()
        elif round == 27:
            alch1 = Monkey("alch", 0.5497395833333, 0.8236111111111)
            alch1.target("strong")
            end_round()
        elif round == 28:
            end_round(6)
        elif round == 29:
            end_round(7)
        elif round == 30:
            spike1 = Monkey("spike", 0.5268229166667, 0.4347222222222)
            end_round()
        elif round == 31:
            end_round(8)
        elif round == 32:
            spike2 = Monkey("spike", 0.0955729166667, 0.2625)
            end_round()
        elif round == 33:
            end_round(11)
        elif round == 34:
            spike2.upgrade(["0-0-1", "0-0-2"])
            spike2.target("close")
            tack1.upgrade(["0-0-2", "0-0-3"])
            end_round(2)
        elif round == 35:
            tack1.upgrade(["1-0-3", "2-0-3"])
            dart4.upgrade(["1-0-0"])
            alch1.upgrade(["1-0-0"])
            end_round(3)
        elif round == 36:
            ability(1)
            end_round(10)
        elif round == 37:
            alch1.target("close")
            wait(11)
            click(0.5653645833333, 0.3430555555556)
            end_round(5)
        elif round == 38:
            ability(1, 9.75)
            tack1.upgrade(["2-0-4"])
            end_round(4)
        elif round == 39:
            wait(17)
            alch1.upgrade(["2-0-0", "3-0-0"])
            end_round()
        elif round == 40:
            end_round(4)
        elif round == 41:
            spike1.upgrade(["1-0-0"])
            spike2.upgrade(["1-0-2"])
            dart2.upgrade(["0-3-1", "0-3-2"])
            dart4.upgrade(["2-0-0", "3-0-0", "3-0-1", "3-0-2"])
            end_round(2)
        elif round == 42:
            wait(2)
            click(0.5653645833333, 0.3430555555556)
            click(0.3059895833333, 0.3421296296296)
            end_round(4)
        elif round == 43:
            wizard2 = Monkey("wizard", 0.0997395833333, 0.3550925925926)
            wizard2.upgrade(["0-1-0"])
            ability(1, 4.5)
            wizard1 = Monkey("wizard", 0.7497395833333, 0.4032407407407)
            wizard1.upgrade(["0-1-0", "0-1-1", "0-1-2"])
            end_round(2)
        elif round == 44:
            alch1.upgrade(["3-1-0", "3-2-0"])
            alch1.target("strong")
            end_round(5)
        elif round == 45:
            wizard2.upgrade(["0-1-1", "0-1-2"])
            wait(20)
            wizard2.upgrade(["0-2-2"])
            wizard1.upgrade(["0-2-2"])
            end_round(2)
        elif round == 46:
            end_round(8)
        elif round == 47:
            wait(1.5)
            click(0.5653645833333, 0.3430555555556)
            click(0.3059895833333, 0.3421296296296)
            end_round(8)
        elif round == 48:
            wizard2.upgrade(["0-3-2"])
            end_round(11)
        elif round == 49:
            dart4.upgrade(["4-0-2"])
            dart4.target("first")
            ice1 = Monkey("ice", 0.40390625, 0.9291666666667)
            ice1.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0"])
            end_round(10)
        elif round == 50:
            ability(1, 1.25)
            village1 = Monkey("village", 0.47890625, 0.9439814814815)
            village1.upgrade(["1-0-0", "2-0-0", "2-0-1", "2-0-2"])
            end_round(6)
        elif round == 51:
            end_round(11)
        elif round == 52:
            ice1.upgrade(["4-1-0"])
            end_round(10)
        elif round == 53:
            end_round(14)
        elif round == 54:
            wait(3.5)
            click(0.3059895833333, 0.3421296296296)
            alch2 = Monkey("alch", 0.03203125, 0.1476851851852)
            alch2.upgrade(["1-0-0", "2-0-0", "3-0-0"])
            village1.upgrade(["3-0-2"])
            end_round(5)
        elif round == 55:
            spike2.upgrade(["2-0-2", "3-0-2"])
            end_round(2)
        elif round == 56:
            end_round(8)
        elif round == 57:
            end_round(12)
        elif round == 58:
            wizard1.upgrade(["0-3-2"])
            end_round(20)
        elif round == 59:
            dart5.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-1-0", "4-2-0"])
            end_round(10)
        elif round == 60:
            dart6 = Monkey("dart", 0.1013020833333, 0.4125)
            dart6.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
            end_round(2)
        elif round == 61:
            change_autostart()
            dart6.upgrade(["4-2-0"])
        elif round == 63:
            spike1.upgrade(["2-0-0", "3-0-0"])
            wait(4.5)
            ability(2)
        elif round == 64:
            spike1.upgrade(["3-1-0", "3-2-0"])
        elif round == 70:
            spike2.upgrade(["4-2-0"])
        elif round == 71:
            alch2.upgrade(["3-0-1"])
        elif round == 72:
            alch3 = Monkey("alch", 0.4877604166667, 0.4662037037037)
            alch3.upgrade(["1-0-0", "2-0-0"])
        elif round == 73:
            alch3.upgrade(["3-0-0", "3-0-1"])
        elif round == 75:
            wait(8)
            click(0.3059895833333, 0.3421296296296)
        elif round == 76:
            ability(2, 0.75)
        elif round == 78:
            ability(2, 4)
            ability(2, 26.5)
        elif round == 79:
            dart5.upgrade(["5-2-0"])
            alch4 = Monkey("alch", 0.72890625, 0.2689814814815)
            village2 = Monkey("village", 0.7424479166667, 0.1986111111111)
            village2.upgrade(["0-0-1", "0-0-2", "1-0-2", "2-0-2"])
        elif round == 81:
            alch4.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
            glue3 = Monkey("glue", 0.67109375, 0.2310185185185)
            glue3.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-1-3"])
            glue3.target("strong")
        elif round == 82:
            glue3.upgrade(["0-2-3", "0-2-4"])
        elif round == 83:
            boomer1 = Monkey("boomer", 0.6700520833333, 0.2884259259259)
            boomer1.upgrade(["0-0-1", "0-0-2", "0-0-3"])
            boomer1.target("strong")
        elif round == 84:
            boomer1.upgrade(["0-0-4", "0-1-4", "0-2-4"])
            boomer2 = Monkey("boomer", 0.6700520833333, 0.349537037037)
            boomer2.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
            boomer2.target("strong")
        elif round == 85:
            alch5 = Monkey("alch", 0.3783854166667, 0.8217592592593)
            alch5.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 86:
            glue4 = Monkey("glue", 0.3684895833333, 0.9236111111111)
            glue4.upgrade(["0-0-1", "0-0-2"])
            glue4.target("strong")
        elif round == 87:
            glue4.upgrade(["0-0-3", "0-1-3", "0-2-3"])
        elif round == 88:
            engi2 = Monkey("engineer", 0.8080729166667, 0.1532407407407)
            engi2.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1", "0-3-2"])
            engi2.special(1, 0.77890625, 0.4291666666667)
        elif round == 89:
            village2.upgrade(["3-0-2"])
        elif round == 91:
            glue4.upgrade(["0-2-4"])
        elif round == 95:
            ability(2, 3)
        elif round == 97:
            ice1.upgrade(["5-1-0", "5-2-0"])
        elif round == 98:
            change_autostart()
            wait(16)
            click(0.3059895833333, 0.3421296296296)
            village3 = Monkey("village", 0.30390625, 0.875462962963)
            village3.upgrade(["0-1-0", "0-2-0", "1-2-0"])
            end_round(3)
        elif round == 99:
            tack2 = Monkey("tack", 0.55078125, 0.9736111111111)
            tack2.upgrade(["1-0-0", "2-0-0", "2-0-1", "2-0-2", "2-0-3", "2-0-4"])
            tack3 = Monkey("tack", 0.55078125, 0.8791666666667)
            tack3.upgrade(["1-0-0", "2-0-0", "2-0-1", "2-0-2", "2-0-3", "2-0-4"])
            change_autostart()
            end_round()
        elif round == 100:
            ability(1, 2)
            ability(2, 6)
