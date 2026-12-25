"""Functions that handle in-game menu navigation before and after each game.

Menu navigation is done with simulating mouse inputs on predetermined locations.
Initial start condition is to search for main menu 'Play' button using ocr.
"""

from __future__ import annotations
from typing import TYPE_CHECKING
import sys
import time

import pyautogui

if sys.platform != "darwin":
    from pynput import keyboard

from bot import _maindata, kb_mouse, locations
from bot.commands.flow import AutoStart
from bot.commands.hero import Hero
from bot.commands.monkey import Monkey
import bot.hotkeys
from bot.kb_mouse import ScreenRes
from bot.locations import get_click, get_text, get_locationdict
from bot.ocr.ocr import weak_substring_check
from bot.ocr.ocr_reader import OCR_READER
from bot.ocr.ocr import reset_mss
from bot.rounds import Rounds
from bot.times import PauseControl
from customprint import cprint, dprint

if TYPE_CHECKING:
    from typing import Any
if sys.platform == "win32":
    import win32gui

MENU_TIMELIMIT: float = 10
MAPSEARCH_LIMIT: float = 5


def _scroll_down_heroes() -> None:
    """Scrolls down hero screen allowing access to more heroes."""
    kb_mouse.move_cursor(get_click("menu", "heroscreen_scroll"))

    # before move_cursor alone was enough, now the hero scroll panel area must be clicked first, or scrolling won't
    # do anything.
    kb_mouse.click(get_click("menu", "heroscreen_scroll"))
    time.sleep(0.3)

    for _ in range(4):
        pyautogui.scroll(clicks=-1000)
        time.sleep(0.1)


def _choose_hero(hero_name: str | None) -> bool:
    """In menu screen, chooses the correct hero.

    Can also choose set None so hero won't change - useful in modes like deflation where hero might not be necessary.

    Updates current hero name for Hero class.

    Args:
        hero_name: Lower/uppercase doesn't matter, only that name is spelled correctly.

    Returns:
        If hero selection could be verified (even if None) return True; otherwise hero selection screen couldn't be
        processed and returns False.
    """
    hero_dict: dict[str, Any] = get_locationdict()["CLICK"]

    all_heroes = (tuple(hero_dict["heroes"].keys()), tuple(hero_dict["heroes2"].keys()))
    if hero_name is None or hero_name.lower() not in set().union(*all_heroes):
        cprint("No hero used in current plan")
        Hero.current_plan_hero_name = hero_name
        return True
    else:
        cprint("Selecting", hero_name.capitalize(), "as hero... ", end="")
        kb_mouse.click(get_click("menu", "hero_window"))
        start: float = time.time()
        loop: bool = True
        while loop:
            for letter in ("s", "e", "l", "e", "c", "t", "e", "d"):
                if not weak_substring_check(
                    letter, (0.5296875, 0.5472222222222, 0.6338541666667, 0.5916666666667), OCR_READER
                ):
                    if time.time() - start >= MENU_TIMELIMIT:
                        return False
                    time.sleep(0.3)
                else:
                    loop = False
                    break

        if hero_name.lower() in hero_dict["heroes"]:
            kb_mouse.click(get_click("heroes", hero_name.lower()))
            Hero.current_plan_hero_name = hero_name
        elif hero_name.lower() in hero_dict["heroes2"]:
            _scroll_down_heroes()
            kb_mouse.click(get_click("heroes2", hero_name.lower()))
            Hero.current_plan_hero_name = hero_name

    time.sleep(0.3)
    kb_mouse.click(get_click("menu", "hero_select"))
    time.sleep(0.3)
    kb_mouse.press_esc()
    cprint("Hero selected!")
    return True


def _choose_map(map_name: str) -> bool:
    """Chooses correct map by first clicking the map search bar and then typing the map name.

    Args:
        map_name: Map name.

    Returns:
        A boolean indicating if map selection was successful. If False value is returned, it allows for bot to return
            to main menu screen.
    """
    start: float = time.time()
    loop: bool = True
    while loop:
        for letter in ("p", "l", "a", "y"):
            if not weak_substring_check(letter, get_text("menu", "menu_playtext"), OCR_READER):
                if time.time() - start >= MENU_TIMELIMIT:
                    return False
                time.sleep(0.3)
            else:
                loop = False
                break
    time.sleep(0.5)

    map_str = map_name.replace("_", " ")
    kb_mouse.click(get_click("menu", "menu_play"))
    start = time.time()
    search_found = 0
    time.sleep(0.4)
    kb_mouse.click(get_click("menu", "search_map"))
    if _maindata.maindata["bot_vars"]["windowed"]:
        loop = True
        while time.time() - start <= MAPSEARCH_LIMIT and loop:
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
            while time.time() - start <= MAPSEARCH_LIMIT and loop:
                for letter in ("s", "e", "a", "r", "c", "h"):
                    if weak_substring_check(letter, get_text("menu", "map_searchtext"), OCR_READER):
                        search_found = 1
                        loop = False
                        break
                    else:
                        time.sleep(0.3)
            if not search_found:
                return False

    time.sleep(0.4)
    kb_mouse.click(get_click("menu", "search_map_bar"))
    time.sleep(0.4)
    # types map name to search bar
    if sys.platform == "darwin":  # for mac testers: use pyautogui, pynput caused crashes before
        pyautogui.write(map_str)
    else:
        keyboard.Controller().type(map_str)
    kb_mouse.click(get_click("menu", "choose_map"))
    return True


def _choose_diff(d: str) -> None:
    """Chooses correct difficulty setting.

    Difficulties are written all capitalized.

    Args:
        d: Difficulty.
    """
    kb_mouse.click(get_click("difficulty", d))


def _choose_mode(m: str) -> None:
    """Chooses correct game mode.

    Modes are written all capitalized.

    Args:
        m: Game mode.
    """
    if m == "STANDARD":
        kb_mouse.click(get_click("modes", "standard"))
    elif m in {"PRIMARY", "MILITARY", "MAGIC"}:
        kb_mouse.click(get_click("modes", "top_left"))
    elif m in {"DEFLATION", "APOPALYPSE", "DOUBLE_HP"}:
        kb_mouse.click(get_click("modes", "top_middle"))
    elif m == "HALF_CASH":
        kb_mouse.click(get_click("modes", "top_right"))
    elif m in {"REVERSE", "ALTERNATE", "SANDBOX"}:  # sandbox on easy difficulty
        kb_mouse.click(get_click("modes", "bottom_left"))
    elif m == "IMPOPPABLE":
        kb_mouse.click(get_click("modes", "bottom_middle"))
    elif m == "CHIMPS":
        kb_mouse.click(get_click("modes", "bottom_right"))
    kb_mouse.click(get_click("menu", "save_overwrite"))  # if a previous save exists, overwrite it.


def _reset_global_targeting() -> None:
    Monkey._wingmonkey = False
    Monkey._elite_sniper = False


def _init_resolution_data() -> None:
    bot_vars_dict = _maindata.maindata["bot_vars"]
    customres_val: bool = bot_vars_dict["check_resolution"]
    if customres_val:
        resolution_val: tuple[int, ...] = tuple(map(int, bot_vars_dict["custom_resolution"].split("x")))
        ScreenRes.update_res(resolution_val[0], resolution_val[1])
    else:
        ScreenRes.update_res(ScreenRes.BASE_RES[0], ScreenRes.BASE_RES[1])

    ingameres_val: bool = bot_vars_dict["check_ingame_resolution"]
    if ingameres_val:
        ingame_shift_val: tuple[int, ...] = tuple(map(int, bot_vars_dict["ingame_res_shift"].split("x")))
        ScreenRes.update_shift(ingame_shift_val[0], ingame_shift_val[1])
        locations.update_customlocations(locations._custom_locations, _maindata.maindata["custom_locations"])
        cprint("#Custom location values loaded.")

    windowed_val: bool = bot_vars_dict["windowed"]
    if windowed_val:
        winpos_val: str = bot_vars_dict["windowed_position"]
        if winpos_val == "auto" and sys.platform == "win32":
            ScreenRes.update_winpos_status("auto")
            try:
                ScreenRes._phandle = win32gui.FindWindow(None, "BloonsTD6")
                winrect = win32gui.GetWindowRect(ScreenRes._phandle)
                ScreenRes.update_res(winrect[2] - winrect[0], winrect[3] - winrect[1])  # auto-update window res
            except Exception:
                cprint("Can't find Bloons TD 6 game instance. Stop bot, open the game and try again.")
                while True:
                    time.sleep(1)
        elif winpos_val == "centered":
            ScreenRes.update_winpos_status("centered")
        else:
            ScreenRes.update_winpos_status("custom")
            winpos: tuple[int, ...] = tuple(map(int, bot_vars_dict["windowed_position"].split("x")))
            ScreenRes.update_winpos(winpos[0], winpos[1])


def _update_external_variables(begin_r: int, end_r: int, recorded_res_x: int, recorded_res_y: int) -> None:
    """Initializes all external class-level variables used within bot package.

    This function should only be called by 'load'.

    Args:
        begin_r: First round.
        end_r: Final round.
    """
    _maindata.maindata["internal"]["defeat_status"] = False
    _maindata.maindata["internal"]["paused"] = False
    _maindata.maindata["bot_vars"]["check_ingame_resolution"] = False
    ScreenRes.update_shift(0, 0)  # shift must not be applied during menu navigation
    ScreenRes.update_winpos_status("centered")

    bot.hotkeys.generate_hotkeys(bot.hotkeys.hotkeys, _maindata.maindata["hotkeys"])

    Rounds.begin_round, Rounds.end_round = begin_r, end_r
    Rounds.exit_type = "defeat"
    AutoStart.called_forward = False
    PauseControl.pause_length = 0

    _reset_global_targeting()

    reset_mss()
    _init_resolution_data()

    x, y = ScreenRes.get_res()

    # use default placements if resolutions match, or if plan coordinates are <= (0, 0).
    # otherwise, use custom mode (e.g. add offsets)
    if (int(x) == int(recorded_res_x) and int(y) == int(recorded_res_y)) or recorded_res_x <= 0 or recorded_res_y <= 0:
        Monkey.set_placement_mode(Monkey.PlacementMode.DEFAULT)
    else:
        Monkey.set_placement_mode(Monkey.PlacementMode.OFFSET)
        dprint("=> Plan res != bot res: offset mode enabled")


def _start_plan() -> None:
    """Resets counter if mouse moves during it."""
    cprint("Starting plan in...", end=" ")
    timer: int = 3
    x, y = pyautogui.position()
    while timer > 0:
        for i in range(3, 0, -1):
            if (x, y) != tuple(pyautogui.position()):
                cprint("\nMouse moved, reseting timer!")
                cprint("Starting plan in...", end=" ")
                time.sleep(0.1)
                timer = 3
                x, y = pyautogui.position()
                break
            cprint(i, end=" ", flush=True)
            time.sleep(1)
            timer -= 1
    cprint()
    cprint("--> *Bot running*")


def init_ocr_and_res_data() -> None:
    """Handles ocr and resolution data initialization.

    Should be called in farming mode before the first ocr check, that is, the main menu play button text check.
    """
    reset_mss()
    _init_resolution_data()


def load(
    map_name: str,
    diff: str,
    mode: str,
    begin_round: int,
    end_round: int,
    hero: str,
    record_res_x: int,
    record_res_y: int,
    farm: bool = False,
) -> tuple[int, int]:
    """Sets up pre-game conditions for the plan by choosing correct hero, map, difficulty and game mode.

    Updates begin and end rounds for bot.rounds.

    Args:
        map_name: Map name.
        diff: Difficulty setting.
        mode: Game mode.
        begin_round: First round of selected game mode.
        end_round: Final round of selected game mode.
        hero: Hero name.
        farm: ...

    Returns:
        Begin and end rounds.
    """
    _update_external_variables(begin_round, end_round, record_res_x, record_res_y)

    if _maindata.debug_get_mode() == _maindata.Debug.SETUP_STATIC_STATE:
        _maindata.debug_set_ignore_flag(True)
        return begin_round, end_round

    loop: bool = True
    if not farm:
        cprint("Searching for main menu screen...")
        while loop:
            for letter in ("p", "l", "a", "y"):
                if not weak_substring_check(letter, get_text("menu", "menu_playtext"), OCR_READER):
                    time.sleep(0.3)
                else:
                    loop = False
                    break
        _start_plan()
        if not _choose_hero(hero):
            return 0, 0
        if not _choose_map(map_name):
            return 0, 0
    if _maindata.debug_get_mode() == _maindata.Debug.POS_STATIC:
        _choose_diff("EASY")
        _choose_mode("SANDBOX")
    else:
        _choose_diff(diff)
        _choose_mode(mode)

    return begin_round, end_round
