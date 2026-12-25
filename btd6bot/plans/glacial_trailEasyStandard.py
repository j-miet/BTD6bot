"""
[Resolution] -
[Hero] Sauda
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0

mortar 0-0-0

druid 1-3-0

spike 2-0-3
engineer 4-2-0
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
            engi_temp = Monkey("engineer", 0.1533854166667, 0.5162037037037)
            dart_temp = Monkey("dart", 0.72890625, 0.6430555555556)
        elif round == 6:
            engi_temp.sell()
            Hero(0.1533854166667, 0.5162037037037)
        elif round == 14:
            engi = Monkey("engineer", 0.1018229166667, 0.3643518518519)
            engi.upgrade(["0-1-0", "0-2-0", "1-2-0", "2-2-0"])
        elif round == 22:
            druid = Monkey("druid", 0.8174479166667, 0.9365740740741)
            druid.upgrade(["0-1-0"])
        elif round == 23:
            druid.upgrade(["0-2-0"])
        elif round == 24:
            druid.upgrade(["0-3-0"])
        elif round == 25:
            druid.upgrade(["1-3-0"])
            dart_temp.sell()
        elif round == 31:
            mortar = Monkey("mortar", 0.11015625, 0.8810185185185)
            mortar.special(1, 0.2372395833333, 0.449537037037)
        elif round == 32:
            spike = Monkey("spike", 0.7372395833333, 0.6384259259259)
            spike.upgrade(["0-0-1", "0-0-2"])
            spike.target("smart")
        elif round == 35:
            spike.upgrade(["0-0-3", "1-0-3", "2-0-3"])
        elif round == 39:
            engi.upgrade(["3-2-0", "4-2-0"])
