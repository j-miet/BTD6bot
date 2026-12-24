"""
[Resolution] 1920x1080
[Hero] Obyn
[Monkey Knowledge] Yes
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-2-5
glue 0-2-4
desperado 0-0-0

sniper 1-1-0

wizard 4-3-2
druid 0-0-0
mermonkey 4-3-2

village 2-0-2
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
            desp1 = Monkey("desperado", 0.3153645833333, 0.5115740740741)
            desp2 = Monkey("desperado", 0.5533854166667, 0.5384259259259)
        elif round == 8:
            dart1 = Monkey("dart", 0.35078125, 0.4680555555556)
        elif round == 9:
            dart2 = Monkey("dart", 0.51640625, 0.5365740740741)
        elif round == 10:
            mermonkey1 = Monkey("mermonkey", 0.2861979166667, 0.2643518518519)
            dart1.target("close")
            dart2.target("close")
        elif round == 11:
            dart1.target("first")
            dart2.target("first")
        elif round == 13:
            hero = Hero(0.5408854166667, 0.4625)
        elif round == 14:
            hero.target("close", cpos=(0.5372395833333, 0.4643518518519))
            mermonkey2 = Monkey("mermonkey", 0.3440104166667, 0.4013888888889)
        elif round == 15:
            mermonkey3 = Monkey("mermonkey", 0.5830729166667, 0.7069444444444)
        elif round == 17:
            sniper = Monkey("sniper", 0.8278645833333, 0.5486111111111)
            sniper.target("strong")
        elif round == 19:
            wizard = Monkey("wizard", 0.4778645833333, 0.5337962962963)
            wizard.upgrade(["1-0-0"])
        elif round == 21:
            wizard.upgrade(["2-0-0"])
        elif round == 22:
            sniper.upgrade(["1-0-0"])
        elif round == 23:
            sniper.upgrade(["1-1-0"])
        elif round == 25:
            druid1 = Monkey("druid", 0.5059895833333, 0.5902777777778)
        elif round == 28:
            ability(1)
        elif round == 29:
            wizard.upgrade(["3-0-0"])
        elif round == 30:
            wizard.upgrade(["3-0-1", "3-0-2"])
        elif round == 31:
            mermonkey1.upgrade(["0-0-1"])
        elif round == 34:
            mermonkey1.upgrade(["0-1-1", "0-2-1", "0-3-1", "0-3-2"])
        elif round == 35:
            wizard2 = Monkey("wizard", 0.38515625, 0.4421296296296)
            wizard2.upgrade(["0-1-0", "0-1-1", "0-1-2"])
        elif round == 36:
            ability(1)
        elif round == 37:
            druid2 = Monkey("druid", 0.4658854166667, 0.5921296296296)
        elif round == 39:
            wizard2.upgrade(["0-2-2", "0-3-2"])
        elif round == 40:
            ability(1)
        elif round == 41:
            mermonkey2.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-0-1", "3-0-2"])
        elif round == 43:
            village1 = Monkey("village", 0.5643229166667, 0.7847222222222)
            village1.upgrade(["0-0-1", "0-0-2"])
        elif round == 44:
            mermonkey3.upgrade(["0-0-1", "0-0-2"])
            mermonkey4 = Monkey("mermonkey", 0.5111979166667, 0.7930555555556)
            mermonkey4.upgrade(["0-0-1", "0-0-2"])
        elif round == 45:
            mermonkey3.upgrade(["0-1-2", "0-2-2", "0-3-2"])
        elif round == 46:
            mermonkey4.upgrade(["0-1-2", "0-2-2", "0-3-2"])
            mermonkey5 = Monkey("mermonkey", 0.62109375, 0.6652777777778)
        elif round == 47:
            mermonkey5.upgrade(["0-0-1", "0-0-2", "0-1-2", "0-2-2", "0-3-2"])
        elif round == 49:
            mermonkey2.upgrade(["4-0-2"])
            mermonkey6 = Monkey("mermonkey", 0.4778645833333, 0.8393518518519)
            mermonkey6.upgrade(["0-0-1", "0-0-2", "0-1-2", "0-2-2", "0-3-2"])
        elif round == 50:
            village1.upgrade(["1-0-2", "2-0-2"])
        elif round == 51:
            mermonkey7 = Monkey("mermonkey", 0.6825520833333, 0.6893518518519)
            mermonkey7.upgrade(["0-0-1", "0-0-2", "0-1-2", "0-2-2", "0-3-2"])
        elif round == 52:
            mermonkey8 = Monkey("mermonkey", 0.4700520833333, 0.9078703703704)
            mermonkey8.upgrade(["0-0-1", "0-0-2", "0-1-2", "0-2-2", "0-3-2"])
        elif round == 54:
            mermonkey9 = Monkey("mermonkey", 0.72421875, 0.5652777777778)
            # leave this mermonkey to 0-2-2 in order to afford wizard on 61
            mermonkey9.upgrade(["0-0-1", "0-0-2", "0-1-2", "0-2-2", "0-2-2"])
        elif round == 55:
            mermonkey10 = Monkey("mermonkey", 0.42578125, 0.8921296296296)
            mermonkey10.upgrade(["0-0-1", "0-0-2", "0-1-2", "0-2-2", "0-3-2"])
        elif round == 61:
            ability(1)
            wizard.upgrade(["4-0-2"])
        elif round == 62:
            ability(1)
            village2 = Monkey("village", 0.41796875, 0.624537037037)
            village2.upgrade(["1-0-0"])
        elif round == 63:
            village2.upgrade(["2-0-0", "2-0-1", "2-0-2"])
        elif round == 74:
            dart1.upgrade(["0-1-0", "0-2-0", "0-2-1", "0-2-2", "0-2-3", "0-2-4"])
        elif round == 79:
            dart1.upgrade(["0-2-5"])
