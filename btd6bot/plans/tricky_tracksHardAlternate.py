"""
[Resolution] 1920x1080
[Hero] Etienne
[Monkey Knowledge] Yes
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-2
boomer 4-0-2

sniper 4-2-5

ninja 4-0-4
mermonkey 4-0-2

farm 2-0-3
engi 4-2-0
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
            hero = Hero(0.4565104166667, 0.5615740740741)
            dart1 = Monkey("dart", 0.3481770833333, 0.3958333333333)
        elif round == 5:
            ninja1 = Monkey("ninja", 0.50234375, 0.5578703703704)
        elif round == 6:
            dart1.upgrade(["0-0-1", "0-0-2"])
        elif round == 8:
            sniper1 = Monkey("sniper", 0.7752604166667, 0.6069444444444)
            sniper1.target("strong")
        elif round == 10:
            sniper1.upgrade(["1-0-0"])
        elif round == 11:
            ninja2 = Monkey("ninja", 0.35703125, 0.4606481481481)
        elif round == 12:
            sniper1.upgrade(["1-1-0"])
        elif round == 14:
            boomer1 = Monkey("boomer", 0.3955729166667, 0.4115740740741)
            boomer1.upgrade(["0-0-1"])
        elif round == 15:
            ability(1)
            boomer1.upgrade(["1-0-1"])
        elif round == 16:
            boomer1.upgrade(["2-0-1"])
        elif round == 17:
            boomer1.upgrade(["2-0-2"])
        elif round == 19:
            boomer1.upgrade(["3-0-2"])
        elif round == 21:
            boomer2 = Monkey("boomer", 0.4674479166667, 0.6291666666667)
            boomer2.upgrade(["0-0-1"])
        elif round == 23:
            boomer2.upgrade(["0-0-2", "1-0-2"])
        elif round == 24:
            boomer2.upgrade(["2-0-2"])
        elif round == 26:
            boomer2.upgrade(["3-0-2"])
        elif round == 27:
            ability(1, 4)
        elif round == 31:
            boomer1.upgrade(["4-0-2"])
        elif round == 34:
            boomer2.upgrade(["4-0-2"])
        elif round == 35:
            engi1 = Monkey("engineer", 0.3934895833333, 0.3486111111111)
        elif round == 36:
            engi1.upgrade(["0-1-0", "1-1-0", "1-2-0", "2-2-0"])
        elif round == 37:
            engi2 = Monkey("engineer", 0.42578125, 0.6300925925926)
            engi2.upgrade(["0-1-0", "1-1-0", "1-2-0", "2-2-0"])
        elif round == 38:
            engi2.upgrade(["3-2-0"])
        elif round == 39:
            engi1.upgrade(["3-2-0"])
            sniper1.upgrade(["1-2-0"])
        elif round == 40:
            ability(1)
            sniper1.upgrade(["2-2-0"])
        elif round == 42:
            ninja1.upgrade(["0-0-1", "1-0-1", "1-0-2", "2-0-2"])
            ninja2.upgrade(["0-0-1", "1-0-1", "1-0-2", "2-0-2"])
        elif round == 43:
            ability(1)
        elif round == 44:
            farm1 = Monkey("farm", 0.8106770833333, 0.8041666666667)
            move_cursor(0.8106770833333, 0.8041666666667)
            farm1.upgrade(["1-0-0", "2-0-0"])
        elif round == 45:
            farm1.upgrade(["2-0-1", "2-0-2"])
        elif round == 46:
            farm1.upgrade(["2-0-3"])
        elif round == 48:
            engi1.upgrade(["4-2-0"])
        elif round == 49:
            engi2.upgrade(["4-2-0"])
            ninja1.upgrade(["3-0-2"])
        elif round == 50:
            ability(1)
            sniper1.upgrade(["3-2-0"])
        elif round == 52:
            ability(1)
            sniper1.upgrade(["4-2-0"])
        elif round == 53:
            ability(2)
            ninja2.upgrade(["2-0-3"])
        elif round == 55:
            ability(2)
            ninja1.upgrade(["4-0-2"])
        elif round == 56:
            farm2 = Monkey("farm", 0.72109375, 0.9189814814815)
            move_cursor(0.72109375, 0.9189814814815)
            farm2.upgrade(["1-0-0", "2-0-0"])
        elif round == 57:
            farm2.upgrade(["2-0-1", "2-0-2", "2-0-3"])
        elif round == 58:
            sniper2 = Monkey("sniper", 0.70390625, 0.6939814814815)
        elif round == 59:
            sniper2.upgrade(["1-0-0", "1-0-1", "1-0-2", "2-2-0"])
        elif round == 60:
            sniper2.upgrade(["3-0-2"])
        elif round == 61:
            sniper2.upgrade(["4-0-2"])
        elif round == 62:
            mermonkey1 = Monkey("mermonkey", 0.5325520833333, 0.5189814814815)
            mermonkey1.upgrade(["1-0-0", "1-0-1", "2-0-1", "2-0-2"])
        elif round == 63:
            mermonkey1.upgrade(["3-0-2"])
            mermonkey2 = Monkey("mermonkey", 0.4372395833333, 0.3449074074074)
            mermonkey2.upgrade(["1-0-0", "1-0-1", "2-0-1", "3-0-1", "3-0-2"])
        elif round == 65:
            mermonkey1.upgrade(["4-0-2"])
        elif round == 67:
            mermonkey2.upgrade(["4-0-2"])
        elif round == 68:
            mermonkey3 = Monkey("mermonkey", 0.6309895833333, 0.4069444444444)
            mermonkey3.upgrade(["0-0-1", "0-0-2"])
        elif round == 69:
            mermonkey4 = Monkey("mermonkey", 0.5216145833333, 0.2300925925926)
            mermonkey4.upgrade(["0-0-1", "0-0-2"])
        elif round == 70:
            ability(2)
            sniper3 = Monkey("sniper", 0.82109375, 0.5421296296296)
            sniper3.upgrade(["0-1-0", "0-1-1", "0-2-1", "0-2-2"])
        elif round == 71:
            sniper3.upgrade(["0-2-3"])
        elif round == 73:
            sniper3.upgrade(["0-2-4"])
        elif round == 76:
            farm1.sell()
            farm2.sell()
            ability(1)
            sniper3.upgrade(["0-2-5"])
        elif round == 77:
            ability(2)
        elif round == 78:
            ninja2.upgrade(["2-0-4"])
