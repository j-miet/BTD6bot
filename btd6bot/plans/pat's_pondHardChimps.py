"""
[Resolution] 1920x1080
[Hero] Obyn
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-3-2
tack 2-0-5

sniper 0-2-5

alch 5-0-0

spike 2-3-0
village 4-2-0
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
            dart1 = Monkey("dart", 0.08671875, 0.5680555555556)
            druid = Monkey("druid", 0.78984375, 0.4458333333333)
        elif round == 8:
            tack = Monkey("tack", 0.7794270833333, 0.549537037037)
        elif round == 11:
            hero = Hero(0.81796875, 0.5550925925926)
        elif round == 13:
            dart1.upgrade(["0-1-0", "0-2-0"])
        elif round == 15:
            dart1.upgrade(["0-3-0"])
        elif round == 16:
            dart1.upgrade(["0-3-1", "0-3-2"])
        elif round == 17:
            sniper = Monkey("sniper", 0.8361979166667, 0.6050925925926)
        elif round == 19:
            druid.upgrade(["0-1-0", "0-2-0"])
        elif round == 25:
            druid.upgrade(["0-3-0", "1-3-0"])
        elif round == 30:
            sniper.upgrade(["0-1-0", "0-2-0", "0-2-1", "0-2-2"])
        elif round == 35:
            sniper.upgrade(["0-2-3"])
        elif round == 39:
            click(0.65390625, 0.4958333333333)
            click(0.7174479166667, 0.5791666666667)
            wait(1)
            sniper.upgrade(["0-2-4"])
        elif round == 40:
            click(0.45078125, 0.1847222222222)
            click(0.5049479166667, 0.2458333333333)
        elif round == 41:
            click(0.4143229166667, 0.8050925925926)
            click(0.4559895833333, 0.8699074074074)
        elif round == 44:
            village = Monkey("village", 0.79453125, 0.6421296296296)
            village.upgrade(["1-0-0", "2-0-0"])
        elif round == 47:
            click(0.2028645833333, 0.5069444444444)
            click(0.2518229166667, 0.5810185185185)
        elif round == 48:
            ability(1)
            tack.upgrade(["1-0-0", "2-0-0", "2-0-1", "2-0-2", "2-0-3"])
        elif round == 49:
            ability(1)
        elif round == 50:
            sniper.upgrade(["0-2-5"])
        elif round == 54:
            village.upgrade(["3-0-0"])
        elif round == 58:
            tack.upgrade(["2-0-4"])
            alch = Monkey("alch", 0.75390625, 0.6032407407407)
        elif round == 59:
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0"])
        elif round == 61:
            village.upgrade(["3-1-0", "3-2-0"])
        elif round == 72:
            tack.upgrade(["2-0-5"])
        elif round == 87:
            alch.upgrade(["5-0-0"])
        elif round == 89:
            village.upgrade(["4-2-0"])
        elif round == 91:
            dart2 = Monkey("dart", 0.74140625, 0.6532407407407)
            dart2.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4"])
        elif round == 96:
            dart2.upgrade(["0-1-5", "0-2-5"])
            spike1 = Monkey("spike", 0.83203125, 0.4439814814815)
            spike1.upgrade(["0-1-0", "0-2-0", "0-3-0"])
        elif round == 97:
            spike1.upgrade(["1-3-0", "2-3-0"])
            spike2 = Monkey("spike", 0.76015625, 0.349537037037)
        elif round == 98:
            spike2.upgrade(["0-1-0", "0-2-0", "0-3-0", "1-3-0", "2-3-0"])
            spike3 = Monkey("spike", 0.74453125, 0.2791666666667)
            spike3.upgrade(["0-1-0", "0-2-0", "0-3-0", "1-3-0", "2-3-0"])
