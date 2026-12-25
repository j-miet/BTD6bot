"""
[Resolution] 1920x1080
[Hero] Sauda
[Monkey Knowledge] Yes
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-3-2
boomer 4-2-4

sniper 2-2-0
ace 2-0-3

alch 3-0-0
mermonkey 4-0-2

spike 3-0-4
village 2-2-0
_______________________________________
Created with all monkey knowledge unlocked.
"""

from ._plan_imports import *


def play(data):
    BEGIN, END = menu_start.load(*data)
    round = BEGIN - 1
    map_start = time()
    while round < END + 1:
        round = Rounds.round_check(round, map_start, data[2])
        if round == BEGIN:
            hero = Hero(0.2028645833333, 0.399537037037)
            dart_right = Monkey("dart", 0.56015625, 0.6032407407407)
            sniper_right = Monkey("sniper", 0.51796875, 0.5560185185185)
            dart_right.target("strong")
            sniper_right.target("strong")
        elif round == 5:
            dart_right.upgrade(["0-0-1", "0-0-2"])
        elif round == 7:
            dart_right.upgrade(["0-1-2", "0-2-2"])
        elif round == 9:
            dart_right.upgrade(["0-3-2"])
        elif round == 10:
            ability(1)
            sniper_left = Monkey("sniper", 0.35390625, 0.4921296296296)
            sniper_left.target("strong")
        elif round == 14:
            sniper_left.upgrade(["1-0-0"])
            sniper_right.upgrade(["1-0-0"])
        elif round == 16:
            sniper_left.upgrade(["1-1-0"])
            sniper_right.upgrade(["1-1-0"])
        elif round == 25:
            ace_right = Monkey("ace", 0.5408854166667, 0.4097222222222)
        elif round == 31:
            ace_right.upgrade(["0-0-1", "0-0-2", "0-0-3"])
        elif round == 32:
            ace_right.upgrade(["1-0-3"])
        elif round == 33:
            sniper_right.upgrade(["1-2-0"])
        elif round == 37:
            spike_left1 = Monkey("spike", 0.25546875, 0.5560185185185)
            spike_left1.upgrade(["0-0-1", "0-0-2"])
            spike_left1.target("smart")
        elif round == 38:
            spike_left1.upgrade(["0-0-3"])
        elif round == 39:
            spike_left1.upgrade(["0-0-4", "1-0-4"])
        elif round == 40:
            ability(1, 4)
            ace_right.upgrade(["2-0-3"])
        elif round == 42:
            spike_right1 = Monkey("spike", 0.61640625, 0.4300925925926)
            spike_right1.upgrade(["0-0-1", "0-0-2"])
            spike_right1.target("smart")
            spike_right1.upgrade(["1-0-2"])
        elif round == 43:
            ability(1, 4)
        elif round == 46:
            spike_right1.upgrade(["1-0-3", "1-0-4"])
        elif round == 48:
            boomer_right1 = Monkey("boomer", 0.61640625, 0.524537037037)
            boomer_right1.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-0-1", "4-0-2"])
        elif round == 49:
            boomer_left1 = Monkey("boomer", 0.2455729166667, 0.4856481481481)
            boomer_left1.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-0-1", "3-0-2"])
        elif round == 50:
            boomer_left1.upgrade(["4-0-2"])
        elif round == 51:
            village_right = Monkey("village", 0.5653645833333, 0.5023148148148)
            village_right.upgrade(["0-1-0", "0-2-0"])
        elif round == 54:
            village_right.upgrade(["1-2-0", "2-2-0"])
        elif round == 58:
            village_left = Monkey("village", 0.29609375, 0.4828703703704)
            village_left.upgrade(["0-1-0", "0-2-0", "1-2-0", "2-2-0"])
        elif round == 60:
            boomer_right2 = Monkey("boomer", 0.6158854166667, 0.5902777777778)
            boomer_right2.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
            boomer_right2.target("strong")
        elif round == 62:
            boomer_left2 = Monkey("boomer", 0.2471354166667, 0.4162037037037)
            boomer_left2.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4", "0-1-4", "0-2-4"])
            boomer_left2.target("strong")
        elif round == 71:
            mermonkey_right = Monkey("mermonkey", 0.6627604166667, 0.5328703703704)
            mermonkey_right.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-0-1", "4-0-2"])
        elif round == 72:
            mermonkey_left = Monkey("mermonkey", 0.20390625, 0.4643518518519)
            mermonkey_left.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-0-1", "4-0-2"])
        elif round == 75:
            spike_left2 = Monkey("spike", 0.2028645833333, 0.5569444444444)
            spike_left2.upgrade(["0-0-1", "0-0-2"])
            spike_left2.target("smart")
        elif round == 77:
            spike_left2.upgrade(["1-0-2", "2-0-2", "3-0-2", "4-0-2"])
        elif round == 78:
            spike_right2 = Monkey("spike", 0.66484375, 0.4282407407407)
            spike_right2.upgrade(["0-0-1", "0-0-2"])
            spike_right2.target("smart")
        elif round == 79:
            spike_right2.upgrade(["1-0-2", "2-0-2", "3-0-2"])
            alch_right = Monkey("alch", 0.75859375, 0.3467592592593)
            alch_right.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 80:
            ability(2, 4)
            ability(1, 6)
