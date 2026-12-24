"""
[Resolution] 1920x1080
[Hero] Pat
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
ice 0-3-1

sniper 1-2-0
sub 0-5-2
boat 5-0-2

alch 4-2-0
mermonkey 5-0-4

village 2-3-0
engineer 0-3-2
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
            sub1 = Monkey("sub", 0.5559895833333, 0.8208333333333)
            forward()
            wait(5)
            forward(1)
            sub2 = Monkey("sub", 0.48203125, 0.1412037037037)
            forward(1)
        elif round == 10:
            hero = Hero(0.54140625, 0.6467592592593)
        elif round == 13:
            boat = Monkey("boat", 0.5278645833333, 0.7717592592593)
        elif round == 15:
            sub1.upgrade(["0-0-1"])
        elif round == 16:
            sub1.upgrade(["0-1-1"])
        elif round == 19:
            boat.upgrade(["0-0-1", "0-0-2"])
        elif round == 20:
            boat.upgrade(["1-0-2"])
        elif round == 21:
            boat.upgrade(["2-0-2"])
        elif round == 23:
            ability(1, 2)
        elif round == 27:
            sub1.upgrade(["0-2-1"])
        elif round == 31:
            ability(1, 0.5)
        elif round == 32:
            boat.upgrade(["3-0-2"])
        elif round == 36:
            mermonkey = Monkey("mermonkey", 0.5549479166667, 0.7162037037037)
            mermonkey.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 37:
            mermonkey.upgrade(["3-0-1", "3-0-2"])
        elif round == 39:
            mermonkey.upgrade(["4-0-2"])
        elif round == 40:
            ability(1, 1.25)
        elif round == 46:
            boat.upgrade(["4-0-2"])
        elif round == 47:
            sniper1 = Monkey("sniper", 0.3091145833333, 0.7143518518519)
            sniper1.upgrade(["1-0-0", "1-1-0", "1-2-0"])
            sniper1.target("strong")
        elif round == 48:
            engi = Monkey("engineer", 0.3950520833333, 0.5699074074074)
            engi.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1", "0-3-2"])
            engi.special(1, 0.47578125, 0.7958333333333)
        elif round == 54:
            ability(1, 2.5)
        elif round == 59:
            sniper1.special(1)
        elif round == 61:
            ability(1, 1)
            sub1.target("strong")
        elif round == 63:
            boat.upgrade(["5-0-2"])
            ability(1, 11)
        elif round == 75:
            mermonkey.upgrade(["5-0-2"])
        elif round == 78:
            ice1 = Monkey("ice", 0.5372395833333, 0.6310185185185)
            ice1.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1"])
            village = Monkey("village", 0.6091145833333, 0.7125)
            village.upgrade(["1-0-0", "2-0-0", "2-1-0"])
        elif round == 79:
            village.upgrade(["2-2-0"])
        elif round == 81:
            village.upgrade(["2-3-0"])
        elif round == 82:
            mermonkey2 = Monkey("mermonkey", 0.6028645833333, 0.6291666666667)
            mermonkey2.upgrade(["0-0-1", "0-0-2", "0-0-3"])
        elif round == 83:
            mermonkey2.upgrade(["0-0-4", "1-0-4", "2-0-4"])
            mermonkey2.special(1, 0.5549479166667, 0.7162037037037)
        elif round == 84:
            alch = Monkey("alch", 0.6111979166667, 0.5662037037037)
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "4-1-0", "4-2-0"])
        elif round == 91:
            sub1.upgrade(["0-3-1", "0-4-1"])
        elif round == 94:
            ability(1, 5)
        elif round == 96:
            ability(1, 15)
        elif round == 97:
            ability(2, 5)
        elif round == 98:
            sub1.upgrade(["0-5-1"])
            sub1.upgrade(["0-5-2"])
            glue = Monkey("glue", 0.4893229166667, 0.6912037037037)
            ability(3, 3)
            ability(1, 4)
            glue.upgrade(["0-0-1", "0-0-2", "0-0-3", "0-0-4"])
            glue.target("strong")
        elif round == 99:
            glue.upgrade(["0-1-4"])
        elif round == 100:
            ability(3, 6)
            ability(1, 7)
