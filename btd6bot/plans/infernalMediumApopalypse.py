"""
[Resolution] 1920x1080
[Hero] Psi
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-2
bomb 2-0-4

sniper 0-2-2
sub 2-0-4

alch 3-0-0
druid 1-3-0

village 0-2-0
_______________________________________
Apopalypse round rng might fail you, should work after a few tries, though. This happens on zero monkey knowledge, but
if you have some of the more important ones, this should work 100% of the time.
"""

from ._plan_imports import *


def play(data):
    BEGIN, END = menu_start.load(*data)
    round = BEGIN - 1
    map_start = time()
    while round < END + 1:
        round = Rounds.round_check(round, map_start, data[2])
        if round == BEGIN:
            sub1 = Monkey("sub", 0.27265625, 0.749537037037)
            sub2 = Monkey("sub", 0.6200520833333, 0.2513888888889)
            sub2.upgrade(["0-0-1"])
            sub1.upgrade(["0-0-1"])
            druid1 = Monkey("druid", 0.83359375, 0.6384259259259)
            druid1.upgrade(["0-1-0", "0-2-0"])
            sub1.sell()
            sub2.sell()
            druid1.upgrade(["0-3-0"])
            hero = Hero(0.25546875, 0.1773148148148)
            hero.target("strong")
            druid1.upgrade(["1-3-0"])
            sniper = Monkey("sniper", 0.6377604166667, 0.7884259259259)
            sniper.upgrade(["0-1-0", "0-2-0", "0-2-1", "0-2-2"])
            village = Monkey("village", 0.80078125, 0.5291666666667)
            village.upgrade(["0-1-0", "0-2-0"])
            druid2 = Monkey("druid", 0.83359375, 0.4347222222222)
            druid2.upgrade(["0-1-0", "0-2-0", "0-3-0", "1-3-0"])
            sub1 = Monkey("sub", 0.27265625, 0.749537037037)
            sub1.upgrade(["0-0-1", "0-0-2", "1-0-2", "2-0-2"])
            dart_top = Monkey("dart", 0.2471354166667, 0.2587962962963)
            dart_top.upgrade(["0-0-1", "0-0-2"])
            dart_bot = Monkey("dart", 0.43359375, 0.6458333333333)
            dart_bot.upgrade(["0-0-1", "0-0-2"])
            sub1.upgrade(["2-0-3"])
            bomb_top = Monkey("bomb", 0.4299479166667, 0.3550925925926)
            bomb_top.upgrade(["0-0-1", "0-0-2", "0-0-3", "1-0-3", "2-0-3"])
            alch_top = Monkey("alch", 0.45078125, 0.300462962963)
            alch_top.upgrade(["1-0-0", "2-0-0", "3-0-0"])
            bomb_top.upgrade(["2-0-4"])
            bomb_bot = Monkey("bomb", 0.4190104166667, 0.699537037037)
            bomb_bot.upgrade(["0-0-1", "0-0-2", "0-0-3", "1-0-3", "2-0-3"])
            alch_bot = Monkey("alch", 0.45546875, 0.7013888888889)
            alch_bot.upgrade(["1-0-0", "2-0-0", "3-0-0"])
            bomb_bot.upgrade(["2-0-4"])
            sub2 = Monkey("sub", 0.6200520833333, 0.2513888888889)
            sub2.upgrade(["0-0-1", "0-0-2", "1-0-2", "2-0-2", "2-0-3", "2-0-4"])
            sub1.upgrade(["2-0-4"])
            # because this plan uses the old BEGIN round only logic, it's necessary to force final round here
            # otherwise bot needs to catch up each, skipping each round with 0:00 time. 
            # The actual issue is that bot fails go from 1 to 60 before bot finishes. When the victory screen appears, 
            # bot is unable to read the rounds because text becomes much darker. It hangs on somewhere between 30-50, 
            # not being able to progress
            round = END
