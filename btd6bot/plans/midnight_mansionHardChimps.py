"""
[Resolution] 1920x1080
[Hero] Ezili
[Monkey Knowledge] -
-------------------------------------------------------------
===Monkeys & upgrades required===
dart 0-0-0
ice 4-1-0
glue 0-2-4

sniper 1-3-2

wizard 0-2-5
ninja 1-4-5
alch 3-0-0
druid 1-5-0

village 3-0-2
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
            dart1 = Monkey("dart", 0.7153645833333, 0.249537037037)
            dart2 = Monkey("dart", 0.1518229166667, 0.2550925925926)
            dart3 = Monkey("dart", 0.15390625, 0.3069444444444)
        elif round == 8:
            dart4 = Monkey("dart", 0.7143229166667, 0.3013888888889)
        elif round == 10:
            hero = Hero(0.63828125, 0.1773148148148)
            hero.target("strong")
        elif round == 13:
            click(0.1955729166667, 0.1328703703704)
            click(0.2408854166667, 0.2421296296296)
            wait(1)
            sniper1 = Monkey("sniper", 0.1955729166667, 0.1328703703704)
        elif round == 15:
            sniper2 = Monkey("sniper", 0.16015625, 0.1328703703704)
            sniper2.target("strong")
        elif round == 16:
            sniper3 = Monkey("sniper", 0.17890625, 0.0865740740741)
            sniper3.target("strong")
        elif round == 18:
            sniper2.upgrade(["1-0-0"])
        elif round == 21:
            wizard1 = Monkey("wizard", 0.6736979166667, 0.2532407407407)
            wizard1.upgrade(["0-1-0"])
        elif round == 23:
            wizard1.upgrade(["0-2-0"])
        elif round == 25:
            ability(1, 6)
        elif round == 27:
            sniper1.upgrade(["0-1-0", "0-2-0", "0-2-1"])
        elif round == 28:
            sniper1.upgrade(["0-2-2"])
        elif round == 34:
            sniper1.upgrade(["0-3-2"])
        elif round == 37:
            wizard1.upgrade(["0-3-0", "0-3-1", "0-3-2"])
        elif round == 39:
            alch = Monkey("alch", 0.2986979166667, 0.1847222222222)
            change_autostart()
            wait(13)
            alch.upgrade(["1-0-0", "2-0-0", "3-0-0"])
            change_autostart()
            end_round()
        elif round == 41:
            click(0.6861979166667, 0.1162037037037)
            click(0.7466145833333, 0.2421296296296)
        elif round == 42:
            village = Monkey("village", 0.6861979166667, 0.1162037037037)
            village.upgrade(["0-0-1", "0-0-2"])
        elif round == 43:
            wizard2 = Monkey("wizard", 0.6341145833333, 0.249537037037)
            wizard2.upgrade(["0-1-0", "0-2-0"])
        elif round == 44:
            wizard2.upgrade(["0-2-1", "0-2-2"])
        elif round == 45:
            wizard2.upgrade(["0-2-3"])
        elif round == 46:
            wizard2.upgrade(["0-2-4"])
        elif round == 60:
            wizard2.upgrade(["0-2-5"])
            ability(3, 3)
        elif round == 61:
            village.upgrade(["1-0-2", "2-0-2"])
        elif round == 63:
            druid = Monkey("druid", 0.5955729166667, 0.2606481481481)
            druid.upgrade(["1-0-0", "1-1-0", "1-2-0", "1-3-0"])
        elif round == 65:
            druid.upgrade(["1-4-0"])
        elif round == 80:
            ability(3, 2)
        elif round == 81:
            druid.upgrade(["1-5-0"])
            glue = Monkey("glue", 0.6018229166667, 0.1847222222222)
            glue.target("strong")
            glue.upgrade(["0-1-0", "0-2-0"])
        elif round == 83:
            glue.upgrade(["0-2-1", "0-2-2", "0-2-3", "0-2-4"])
        elif round == 84:
            ninja1 = Monkey("ninja", 0.56328125, 0.1810185185185)
            ninja1.upgrade(["1-0-0", "1-0-1", "1-0-2", "1-0-3"])
        elif round == 85:
            ability(3, 5.5)
        elif round == 87:
            ninja1.upgrade(["1-0-4"])
            ability(3, 3.5)
        elif round == 92:
            ability(3, 6.5)
        elif round == 94:
            ability(3, 3)
        elif round == 96:
            ability(3, 11)
        elif round == 97:
            ninja1.upgrade(["1-0-5"])
            ninja2 = Monkey("ninja", 0.5799479166667, 0.1319444444444)
            ninja2.upgrade(["0-1-0", "0-2-0", "0-3-0"])
        elif round == 98:
            ability(3, 6)
            ninja2.upgrade(["0-4-0"])
            ice = Monkey("ice", 0.6143229166667, 0.1328703703704)
            ice.upgrade(["0-1-0", "1-1-0", "2-1-0", "3-1-0"])
        elif round == 99:
            ice.upgrade(["4-1-0"])
            ability(4, 2)
            village.upgrade(["3-0-2"])
        elif round == 100:
            ability(3, 8)
