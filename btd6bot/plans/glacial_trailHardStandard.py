"""
[Resolution] 1920x1080
[Hero] Sauda
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 5-2-0

mortar 0-2-3

alch 3-0-0
druid 1-3-0

spike 2-0-5
engineer 4-2-0
_______________________________________
Derived from glacial_trailHardChimps.
"""

from ._plan_imports import *


def play(data):
    BEGIN, END = menu_start.load(*data)
    round = BEGIN - 1
    map_start = time()
    while round < END + 1:
        round = Rounds.round_check(round, map_start, data[2])
        if round == BEGIN:
            engi_temp = Monkey("engineer", 0.1653645833333, 0.5032407407407)
            dart_temp = Monkey("dart", 0.7153645833333, 0.6143518518519)
        elif round == 6:
            engi_temp.sell()
            Hero(0.1653645833333, 0.5032407407407)
        elif round == 7:
            dart_temp.sell()
        elif round == 8:
            dart = Monkey("dart", 0.12421875, 0.5060185185185)
            dart.target("strong")
        elif round == 14:
            engi = Monkey("engineer", 0.7153645833333, 0.6143518518519)
            engi.upgrade(["1-0-0", "2-0-0"])
            dart.upgrade(["0-1-0"])
        elif round == 22:
            druid = Monkey("druid", 0.6138020833333, 0.9550925925926)
            druid.upgrade(["0-1-0"])
        elif round == 23:
            druid.upgrade(["0-2-0", "0-3-0"])
        elif round == 25:
            druid.upgrade(["1-3-0"])
        elif round == 31:
            mortar = Monkey("mortar", 0.18046875, 0.9152777777778)
            mortar.special(1, 0.2372395833333, 0.449537037037)
        elif round == 32:
            spike = Monkey("spike", 0.7533854166667, 0.6875)
            spike.upgrade(["0-0-1", "0-0-2"])
            spike.target("smart")
        elif round == 35:
            spike.upgrade(["0-0-3", "1-0-3", "2-0-3"])
        elif round == 39:
            engi.upgrade(["3-0-0", "4-0-0", "4-1-0", "4-2-0"])
        elif round == 42:
            mortar.upgrade(["0-0-1", "0-0-2", "0-0-3"])
        elif round == 43:
            mortar.upgrade(["0-1-3", "0-2-3"])
            dart.upgrade(["1-1-0"])
        elif round == 44:
            dart.upgrade(["2-1-0", "3-1-0", "4-1-0"])
        elif round == 45:
            dart.upgrade(["4-2-0"])
        elif round == 46:
            spike.upgrade(["2-0-4"])
        elif round == 47:
            alch = Monkey("alch", 0.7111979166667, 0.6763888888889)
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 54:
            dart.upgrade(["5-2-0"])
        elif round == 74:
            spike.upgrade(["2-0-5"])
