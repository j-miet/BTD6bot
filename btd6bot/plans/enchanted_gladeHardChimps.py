"""
[Resolution] 1920x1080
[Hero] Etienne
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0

ninja 0-4-0
alch 5-0-0
druid 1-3-0

sub 0-0-0
ace 2-0-4

spike 1-3-0
village 2-0-2
engineer 0-0-0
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
            dart1 = Monkey("dart", 0.3747395833333, 0.8180555555556)
            sub1 = Monkey("sub", 0.58515625, 0.7662037037037)
        elif round == 8:
            engi1 = Monkey("engineer", 0.40390625, 0.7791666666667)
        elif round == 11:
            hero = Hero(0.49921875, 0.8310185185185)
        elif round == 14:
            druid1 = Monkey("druid", 0.4434895833333, 0.7736111111111)
            druid1.target("strong")
        elif round == 15:
            druid1.upgrade(["1-0-0"])
        elif round == 16:
            druid1.upgrade(["1-1-0"])
        elif round == 18:
            druid1.upgrade(["1-2-0"])
        elif round == 21:
            druid1.upgrade(["1-3-0"])
        elif round == 31:
            village1 = Monkey("village", 0.67890625, 0.8550925925926)
            village1.upgrade(["0-0-1", "0-0-2"])
        elif round == 32:
            ace1 = Monkey("ace", 0.7580729166667, 0.9439814814815)
            ace1.upgrade(["0-0-1", "0-0-2"])
        elif round == 35:
            ace1.upgrade(["0-0-3"])
        elif round == 37:
            ability(1, 13)
        elif round == 38:
            ace1.upgrade(["1-0-3", "2-0-3"])
        elif round == 39:
            alch1 = Monkey("alch", 0.7268229166667, 0.8791666666667)
            alch1.upgrade(["1-0-0", "2-0-0"])
        elif round == 40:
            alch1.upgrade(["3-0-0"])
            ability(1)
        elif round == 41:
            village1.upgrade(["1-0-2", "2-0-2"])
        elif round == 43:
            alch1.upgrade(["4-0-0"])
        elif round == 55:
            ace1.upgrade(["2-0-4"])
        elif round == 80:
            ability(2, 2)
        elif round == 81:
            alch1.upgrade(["5-0-0"])
        elif round == 82:
            ace2 = Monkey("ace", 0.6736979166667, 0.9439814814815)
            ace2.upgrade(["1-0-0", "2-0-0", "2-0-1", "2-0-2", "2-0-3"])
        elif round == 88:
            ace2.upgrade(["2-0-4"])
        elif round == 89:
            ace3 = Monkey("ace", 0.73828125, 0.775462962963)
            ace3.upgrade(["1-0-0", "2-0-0"])
        elif round == 91:
            ace3.upgrade(["2-0-1", "2-0-2", "2-0-3"])
        elif round == 93:
            ability(2, 3)
        elif round == 94:
            wait(
                11
            )  # prevents bot from misinterpreting end of round too early, otherwise round 95 ability timing fails
        elif round == 95:
            ability(2, 10)
        elif round == 96:
            ace3.upgrade(["2-0-4"])
        elif round == 97:
            ninja1 = Monkey("ninja", 0.7611979166667, 0.8662037037037)
            ninja1.upgrade(["0-1-0", "0-2-0", "0-3-0"])
            spike1 = Monkey("spike", 0.65703125, 0.7347222222222)
        elif round == 98:
            ninja1.upgrade(["0-4-0"])
            spike1.upgrade(["1-0-0", "1-1-0", "1-2-0", "1-3-0"])
            spike2 = Monkey("spike", 0.62265625, 0.7976851851852)
            spike2.upgrade(["1-0-0", "1-1-0"])
        elif round == 99:
            ability(3, 2.5)
            ability(2)
        elif round == 100:
            spike2.upgrade(["1-2-0", "1-3-0"])
