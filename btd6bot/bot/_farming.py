"""Collection event farming"""

from __future__ import annotations
import sys
import time

import pyautogui
from pynput import keyboard

from bot import _maindata, kb_mouse, menu_start
from bot.commands.hero import Hero
from bot.locations import get_click, get_text
from bot.ocr.ocr import weak_substring_check, strong_delta_check
from bot.ocr.ocr_reader import OCR_READER
from customprint import cprint

_MAPNAMES = {
    "tricky tracks",
    "glacial trail",
    "dark dungeons",
    "sanctuary",
    "ravine",
    "flooded valley",
    "infernal",
    "bloody puddles",
    "workshop",
    "quad",
    "dark castle",
    "muddy puddles",
    "#ouch",
}
"""All expert maps"""


def get_rewardplanname(mapname: str) -> str:
    """Select plan for given mapname.

    Current farming mode setup picks only Easy-Standard plans for each expert map.
    """
    return mapname.replace(" ", "_") + "EasyStandard"


def select_rewardplan() -> str:
    """Selects map with bonus rewards.

    Returns:
        Map name. If no plan is found, return empty string.
    """
    start: float = time.time()
    loop: bool = True

    cprint("Searching for main menu screen...")
    while loop:
        for letter in ("p", "l", "a", "y"):
            if not weak_substring_check(letter, get_text("menu", "menu_playtext"), OCR_READER):
                time.sleep(0.3)
            else:
                loop = False
                break
    time.sleep(0.75)
    kb_mouse.click(get_click("menu", "menu_play"))
    time.sleep(0.4)
    kb_mouse.click(get_click("menu", "search_map"))
    if _maindata.maindata["bot_vars"]["windowed"]:
        loop = True
        while time.time() - start <= menu_start.MAPSEARCH_LIMIT and loop:
            for letter in ("s", "e", "a", "r", "c", "h"):
                if weak_substring_check(letter, get_text("menu", "map_searchtext"), OCR_READER):
                    search_found = 1
                    loop = False
                    break
                else:
                    time.sleep(0.3)

        if not search_found:
            search_found = 0
            kb_mouse.click(get_click("menu", "search_map"), ignore_windowed=True)
            start = time.time()
            while time.time() - start <= menu_start.MAPSEARCH_LIMIT and loop:
                for letter in ("s", "e", "a", "r", "c", "h"):
                    if weak_substring_check(letter, get_text("menu", "map_searchtext"), OCR_READER):
                        search_found = 1
                        loop = False
                        break
                    else:
                        time.sleep(0.3)
            if not search_found:
                return ""

    time.sleep(0.4)
    kb_mouse.click(get_click("menu", "search_map_bar"))
    time.sleep(0.4)
    # types "/COLLECTIONEVENT" to search bar, this shows map for each difficulty with collection reward enabled.
    if sys.platform == "darwin":
        pyautogui.write("/COLLECTIONEVENT")
    else:
        keyboard.Controller().type("/COLLECTIONEVENT")

    # old version clicked the reward button, however button location can change if golden bloons are enabled;
    # for some reason this option is not always there.
    # kb_mouse.click(get_click("menu", "collection_bonusrewards")) <-- old
    time.sleep(0.75)

    cprint("Selecting map with bonus rewards...")
    failurelimit: int = 100
    for check in range(failurelimit):
        for mapname in _MAPNAMES:
            if not strong_delta_check(mapname, get_text("menu", "map_namebotleft"), OCR_READER):
                ...
            else:
                cprint(f"Next map ----> {mapname}\n")
                return get_rewardplanname(mapname)
        if check < failurelimit:
            cprint(f"Failed to detect bonus reward map, retrying [Attempt {check+1}/{failurelimit}]")
    kb_mouse.press_esc()
    time.sleep(0.5)
    return ""


def click_rewardmap() -> None:
    """Click bottom-left location to select map with bonus rewards."""
    kb_mouse.click(get_click("menu", "choose_map_bl"))
    time.sleep(0.3)


def select_defaulthero(hero_name: str = "sauda") -> bool:
    """Select default hero for event farming.

    Returns:
        True if hero selection was successful, otherwise False.
    """
    cprint("Searching menu screen...")
    loop: bool = True
    while loop:
        for letter in ("p", "l", "a", "y"):
            if not weak_substring_check(letter, get_text("menu", "menu_playtext"), OCR_READER):
                time.sleep(0.3)
            else:
                loop = False
                break

    cprint(f"Selecting default hero {hero_name.capitalize()}...", end=" ")
    kb_mouse.click(get_click("menu", "hero_window"))

    start: float = time.time()
    loop = True
    while loop:
        for letter in ("s", "e", "l", "e", "c", "t", "e", "d"):
            if not weak_substring_check(
                letter, (0.5296875, 0.5472222222222, 0.6338541666667, 0.5916666666667), OCR_READER
            ):
                if time.time() - start >= 10:
                    return False
                time.sleep(0.3)
            else:
                loop = False
                break
    kb_mouse.click(get_click("heroes", hero_name.lower()))
    Hero.current_plan_hero_name = hero_name
    time.sleep(0.3)
    kb_mouse.click(get_click("menu", "hero_select"))
    time.sleep(0.3)
    kb_mouse.press_esc()
    cprint("Hero selected.")
    return True
