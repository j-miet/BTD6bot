"""
[Resolution] 1920x1080
[Hero] Obyn
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-2-4

sniper 2-0-5

alch 4-2-0
druid 5-1-4
mermonkey 0-0-0

village 2-0-2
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
            mermonkey1 = Monkey("mermonkey", 0.3986979166667, 0.3189814814815)
            mermonkey2 = Monkey("mermonkey", 0.4966145833333, 0.7162037037037)
        elif round == 8:
            dart = Monkey("dart", 0.39609375, 0.6050925925926)
        elif round == 9:
            dart2 = Monkey("dart", 0.49921875, 0.4291666666667)
        elif round == 12:
            hero = Hero(0.4627604166667, 0.4365740740741)
        elif round == 13:
            druid1 = Monkey("druid", 0.4986979166667, 0.599537037037)
        elif round == 15:
            druid2 = Monkey("druid", 0.3986979166667, 0.5476851851852)
        elif round == 18:
            dart.upgrade(["0-0-1", "0-0-2"])
        elif round == 19:
            dart.upgrade(["0-0-3"])
        elif round == 20:
            dart.upgrade(["0-1-3", "0-2-3"])
        elif round == 21:
            druid3 = Monkey("druid", 0.3997395833333, 0.4865740740741)
        elif round == 23:
            druid2.upgrade(["1-0-0"])
        elif round == 28:
            forward(1)
            # remove darkness
            click(0.18515625, 0.7625)
            wait(0.25)
            click(0.49140625, 0.6050925925926)
            wait(0.25)
            click(0.18515625, 0.2513888888889)
            wait(0.25)
            click(0.49140625, 0.6069444444444)
            wait(0.25)
            click(0.7059895833333, 0.2791666666667)
            wait(0.25)
            click(0.48828125, 0.5921296296296)
            wait(0.25)
            click(0.7268229166667, 0.7976851851852)
            wait(0.25)
            click(0.4903645833333, 0.6050925925926)
            wait(0.25)
            click(0.4549479166667, 0.5162037037037)
            wait(0.25)
            click(0.5143229166667, 0.5384259259259)
            forward(1)
        elif round == 32:
            dart.upgrade(["0-2-4"])
        elif round == 35:
            village = Monkey("village", 0.4434895833333, 0.5884259259259)
        elif round == 36:
            village.upgrade(["0-0-1", "0-0-2"])
            druid2.upgrade(["2-0-0", "2-0-1"])
        elif round == 39:
            druid4 = Monkey("druid", 0.4966145833333, 0.5384259259259)
            druid2.upgrade(["3-0-1", "3-0-2"])
        elif round == 41:
            druid2.upgrade(["4-0-2"])
        elif round == 45:
            druid1.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4"])
        elif round == 48:
            druid3.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4"])
        elif round == 49:
            village.upgrade(["1-0-2", "2-0-2"])
            druid4.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4"])
        elif round == 50:
            alch1 = Monkey("alch", 0.3315104166667, 0.4958333333333)
            alch1.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 51:
            alch1.upgrade(["4-0-0", "4-1-0", "4-2-0"])
        elif round == 53:
            alch2 = Monkey("alch", 0.56484375, 0.5421296296296)
            alch2.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 55:
            alch2.upgrade(["4-0-0", "4-1-0", "4-2-0"])
        elif round == 84:
            druid2.upgrade(["5-0-2"])
        elif round == 88:
            sniper = Monkey("sniper", 0.44765625, 0.7384259259259)
            sniper.target("strong")
            sniper.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "1-0-4", "2-0-4"])
        elif round == 92:
            sniper.upgrade(["2-0-5"])
        elif round == 95:
            sniper2 = Monkey("sniper", 0.39453125, 0.7337962962963)
            sniper2.target("strong")
            sniper2.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "1-0-4", "2-0-4"])
        elif round == 96:
            sniper3 = Monkey("sniper", 0.44140625, 0.7939814814815)
            sniper3.target("strong")
            sniper3.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "1-0-4", "2-0-4"])
        elif round == 97:
            sniper4 = Monkey("sniper", 0.48828125, 0.7819444444444)
            sniper4.target("strong")
            sniper4.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "1-0-4", "2-0-4"])
        elif round == 98:
            sniper5 = Monkey("sniper", 0.3580729166667, 0.724537037037)
            sniper5.target("strong")
            sniper5.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "1-0-4", "2-0-4"])
