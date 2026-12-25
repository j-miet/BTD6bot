"""
[Resolution] 1920x1080
[Hero] Psi
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-3-2
glue 0-2-4

sniper 1-0-0
ace 2-0-4
mortar 0-2-4

alch 4-2-0
mermonkey 4-0-0

spike 2-5-0
village 2-2-0
engineer 0-3-3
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
            dart = Monkey("dart", 0.58671875, 0.6912037037037)
            engi = Monkey("engineer", 0.56171875, 0.7356481481481)
            engi.target("last")
        elif round == 7:
            dart.upgrade(["0-1-0"])
        elif round == 8:
            dart.upgrade(["0-2-0"])
        elif round == 10:
            dart.upgrade(["0-3-0"])
        elif round == 12:
            engi.upgrade(["0-0-1"])
        elif round == 13:
            engi.upgrade(["0-0-2"])
        elif round == 13:
            engi.upgrade(["0-0-3"])
        elif round == 19:
            hero = Hero(0.4080729166667, 0.0652777777778)
            hero.target("strong")
        elif round == 20:
            dart.upgrade(["0-3-1", "0-3-2"])
        elif round == 23:
            sniper = Monkey("sniper", 0.46640625, 0.075462962963)
            sniper.upgrade(["1-0-0"])
            sniper.target("strong")
        elif round == 31:
            ace = Monkey("ace", 0.4205729166667, 0.2365740740741)
            ace.upgrade(["0-0-1", "0-0-2"])
        elif round == 32:
            ace.center(0.4263020833333, 0.999537037037)
        elif round == 34:
            ace.upgrade(["0-0-3"])
        elif round == 35:
            ace.upgrade(["1-0-3"])
        elif round == 36:
            ace.upgrade(["2-0-3"])
        elif round == 38:
            alch = Monkey("alch", 0.4674479166667, 0.299537037037)
        elif round == 39:
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0", "3-1-0", "3-2-0"])
        elif round == 40:
            ability(1, 1)
        elif round == 42:
            village = Monkey("village", 0.4372395833333, 0.149537037037)
            village.upgrade(["0-1-0", "0-2-0"])
        elif round == 44:
            village.upgrade(["1-2-0", "2-2-0"])
        elif round == 45:
            alch.upgrade(["4-2-0"])
        elif round == 58:
            ace.upgrade(["2-0-4"])
        elif round == 64:
            click(0.2059895833333, 0.3717592592593)
            click(0.2643229166667, 0.4476851851852)
        elif round == 65:
            spike = Monkey("spike", 0.2122395833333, 0.4013888888889)
            spike.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-4-0"])
        elif round == 66:
            spike.upgrade(["1-4-0"])
        elif round == 82:
            ability(1, 10)
            ability(3, 12)
        elif round == 83:
            spike.upgrade(["1-5-0", "2-5-0"])
        elif round == 84:
            mermonkey = Monkey("mermonkey", 0.19453125, 0.499537037037)
            mermonkey.upgrade(["1-0-0", "2-0-0", "3-0-0"])
        elif round == 85:
            mermonkey.upgrade(["4-0-0"])
            glue = Monkey("glue", 0.23203125, 0.3458333333333)
            glue.target("strong")
        elif round == 87:
            glue.upgrade(["0-0-1", "0-0-2", "0-1-2"])
        elif round == 88:
            glue.upgrade(["0-1-3", "0-1-4", "0-2-4"])
        elif round == 89:
            engi2 = Monkey("engineer", 0.19453125, 0.3402777777778)
            engi2.upgrade(["0-1-0", "0-2-0", "0-3-0", "0-3-1"])
            engi2.special(1, 0.2278645833333, 0.1143518518519)
        elif round == 93:
            click(0.11328125, 0.8791666666667)  # lower island
            click(0.23828125, 0.8791666666667)
            wait(1)
            mortar = Monkey("mortar", 0.1091145833333, 0.875462962963)
            mortar.upgrade(["0-1-0", "0-2-0", "0-2-1", "0-2-2"])
        elif round == 94:
            mortar.upgrade(["0-2-3", "0-2-4"])
            mortar.special(1, 0.1861979166667, 0.0171296296296)
        elif round == 96:
            engi2.upgrade(["0-4-1"])
        elif round == 98:
            ability(4, xy=(0.4205729166667, 0.2365740740741))
            ability(2, 11)
        elif round == 100:
            ability(3, 3)
