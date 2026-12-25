"""Implements Monkey class.

Monkey class creates a prototype of a monkey and is responsible for
-placing (happens automatically after creating a monkey object) and upgrading them
-changing their targeting priority
-using possible special abilities
-selling them

It also implements
-checking of successful placements and upgrades, which allows queueing up these commands beforehand, for
 example if player can't currently afford a monkey, bot keeps repeating the command until it succeeds.
-checks for correct inputs in coordinate and targeting values. With upgrades, it only checks for non-empty
 inputs.

Special abilities and selling don't have any ocr-level checks like targeting and upgrading do.

Examples of this module can be found in "plans" folder and picking any .py plan file OR checking the documentation of
used method.

All constants required in Monkey are wrapped under _MonkeyConstants class, which Monkey then inherits.
"""

from __future__ import annotations
from enum import Enum
import re
import time

from pynput.keyboard import Key

from bot import _maindata, kb_mouse, times
from bot.hotkeys import hotkeys
from bot.locations import get_text, get_click
import bot.ocr.ocr as ocr
from bot.ocr.ocr import OcrValues
from bot.ocr.ocr_reader import OCR_READER
from bot.rounds import Rounds
from bot.times import PauseControl
from customprint import cprint, dprint


class Monkey:
    """Monkey class: creates all placeable monkeys and implements their common behavior.

    Methods:
    --
        target:
            Change targeting priority of this monkey.
        upgrade:
            Upgrade this monkey.
        special:
            Use special of this monkey.
        sell:
            Sell this monkey.
        robo_target:
            Control targeting of robo monkey's second arm.
        merge:
            Merge beast handlers with another.
        center:
            Change monkey ace centered path location.

    See also:
    --
        ability.ability to use abilities (in plan files, just type ability() to see docs for more info).
        btd6bot -> tools -> show_coordinates or coordinate_tracker, to find coordinates.

    Examples:
        Even if you never refer to a monkey after its placement, it's preferred to save it in a variable for clarity.

        >>>
            Monkey("dart", 0.15, 0.2)

        If multiple monkeys of same type, use descriptive names for variables so it's easy to refer to correct monkey
        later.

        >>> sniper = Monkey("sniper", 0.1, 0.35)
        Placing Sniper... Sniper placed.
        >>> sniper2 = Monkey("sniper", 0.1, 0.25)
        Placing Sniper... Sniper placed.
        >>> super_top = Monkey("super", 0.2, 0.35)
        Placing Super... Super placed.
        >>> super_bottom = Monkey("super", 0.2, 0.25)
        Placing Super... Super placed.
        >>> sniper.target("last")
        Sniper targeting set to 'last'.
        >>> super_bottom.upgrade(["1-0-0", "2-0-0"])
        Upgrading 0-0-0 Super to 1-0-0... Upgraded.
        Upgrading 1-0-0 Super to 2-0-0... Upgraded.
        >>> sniper2.sell()
        Sniper sold!
        >>> super_top.target("strong")
        Super targeting set to 'strong'.
        >>> heli = Monkey("heli", 0.3, 0.1)
        Placing Heli... Heli placed.
        >>> heli.target("lock") # usually, you'd give x=, y= to set where heli hovers, but it's not necessary
        Heli targeting set to 'lock'.
        >>> heli.special(1, x=0.15, y=0.2)
        Heli special 1 used.
        >>> super_bottom.upgrade(["3-0-0", "3-1-0", "3-2-0", "4-2-0", "5-2-0"])
        Upgrading 2-0-0 Super to 3-0-0... Upgraded.
        Upgrading 3-0-0 Super to 3-1-0... Upgraded.
        Upgrading 3-1-0 Super to 3-2-0... Upgraded.
        Upgrading 3-2-0 Super to 4-2-0... Upgraded.
        Upgrading 4-2-0 Super to 5-2-0... Upgraded.
    """

    class PlacementMode(Enum):
        """Enum class for placement modes"""

        DEFAULT = 0
        """Best for fixed positions (no offset needed). Use this in plans without precise placements as it's much
        more effective and handle placement error caused by game stuttering. Good for normal use + long-term farming
        loops."""
        OFFSET = 1
        """Placement verification is top priority. Will stop only after it can place the monkey and verify it. 
        However if game stutters after placement and ocr fails, it cannot recover from already placed monkey. Therefore,
        use this for plans that will most likely require offsets e.g. harder Chimps plans, or just as a default value
        because it's more likely to work on untested resolutions. 

        For best outcome, add some way to identify plan's base resolution so this settings can be ignored on native
        resolution.
        """

    _MONKEY_NAMES = (
        "dart",  # primary
        "boomer",
        "bomb",
        "tack",
        "ice",
        "glue",
        "desperado",
        "sniper",  # military
        "sub",
        "boat",
        "ace",
        "heli",
        "mortar",
        "dartling",
        "wizard",  # magic
        "super",
        "ninja",
        "alch",
        "druid",
        "mermonkey",
        "skywarden",
        "farm",  # support
        "spike",
        "village",
        "engineer",
        "beast",
        "scrapper",
        "hero",  # hero
    )
    _MONKEY_SPECIAL_NAMES = "ace_wing"

    # cardinal directions, rotated clockwise.
    # Order is irrelevant for general use: obviously there's a single optimal offset, but it would need to be recorded
    # for each position, in each plan, for each different screen resolution.
    CLICK_OFFSETS = [
        (1, 0),
        (1, 1),
        (0, 1),
        (-1, 1),
        (-1, 0),
        (-1, -1),
        (0, -1),
        (1, -1),  # first cycle ends here
        (2, 0),  # second cycle, doesn't use pure diagonals; only partial ones like (1, 2) & (2, 1)
        (2, 1),
        (1, 2),
        (0, 2),
        (-1, 2),
        (-2, 1),
        (-2, 0),
        (-1, -2),
        (-2, -1),
        (0, -2),
        (1, -2),
        (2, -1),
    ]
    CLICK_OFFLEN: int = len(CLICK_OFFSETS)

    _placement_mode: PlacementMode = PlacementMode.DEFAULT
    _wingmonkey: bool = False
    _elite_sniper: bool = False

    @staticmethod
    def set_placement_mode(m: PlacementMode) -> None:
        Monkey._placement_mode = m

    def __init__(self, name: str, pos_x: float, pos_y: float, placement_check: bool = True) -> None:
        """Initializes a Monkey by passing it name and position coordinates.

        Args:
            name (str):
                Name of a Monkey.
            pos_x (float):
                X-coordinate location. Value must be on interval [0, 1), or to be more precise, [0.0141, 0.8567]
                because left frame and monkey panel on the right. But bot takes care of invalid values, so this won't
                be repeated under other comments (except right below, because y has different values). Also, monkey
                size matters so you can't place a super monkey right at x=0.0141, but dart works.
            pos_y (float):
                Y-coordinate location. Value must be on interval [0, 1), or actually [0.02593, 0.9731]. Just like with
                pos_x, bot will check correct values, but it won't check monkey size: while a sniper is slim enough,
                trying to place a heli at y=0.02593 doesn't work.
            placement_check (bool=True):
                If bot will verify the monkey was placed. Should always use the default value True unless you know what
                you're doing. Use case: if placed monkey is under life/money/round hud, it can be placed there but
                afterwards clicking on this location does nothing because of hud. To access monkey again, you need to
                update its position slightly away from center and it should work again. To update monkey location, use
                cpos argument for next command.
        """
        self._name = name
        self._pos_x = pos_x
        self._pos_y = pos_y
        self._placement_check = placement_check
        self._panel_pos = self._init_panel_position()
        self._targeting = self._basic_monkey_targeting()
        self._upgrade_path = "0-0-0"
        self._check_init_values()
        self._place()

    def _error(
        self,
        type: str,
        error_object: str | list[str] | list[str | float],
        other: str | list[str] | tuple[str, str] = "",
    ) -> None:
        """Outputs an error message if monkey name/x-position/y-position/target/upgrade is invalid.

        Errors will stop the bot by first printing the message and setting bot to "defeat" state, preventing further
        commands in current plan.

        Args:
            type: Error type.
            error_object: String text or list of strings if object is empty upgrade list or init value checklist.
            other: Additional text string, string list or string tuple, not required. Default value is "".
        """
        obj = error_object
        match type:
            case "init":
                if obj[0] == "-1":
                    cprint(f'\nNAME ERROR "{obj[0]}": monkey name not found.')
                if obj[1] == "-1":
                    cprint(f"\nPOS_X ERROR {obj[1]}: x-coordinate must be within interval [0,1).")
                if obj[2] == "-1":
                    cprint(f"\nPOS_Y ERROR {obj[2]}: y-coordinate must be within interval [0,1).")
            case "target":
                cprint(f'\nTARGET ERROR "{obj}": {obj} is not a valid targeting for {other}.')
            case "upgrade_list":
                cprint("\nUPGRADE LIST ERROR: upgrade list is empty.")
            case "upgrade":
                cprint(f"\nUPGRADE PATH ERROR: upgrade path {obj} in current upgrade list {other} is invalid.")

        time.sleep(1)
        _maindata.maindata["internal"]["defeat_status"] = True
        cprint("\n**An Error has occured. Current game state treated as Defeat**")

    def _init_panel_position(self) -> str:
        """Get upgrade panel position of current monkey.

        Side where upgrade panel opens. This is always relative to middle x-coordinate of non-panel
        screen i.e. somewhere around 0.42-0.44. Panel opens to the opposite side of this relative position e.g. monkey
        to the left has panel on right. Values are "left", "right" and "middle". Last value is only needed as a
        placeholder because different resolutions could change the panel opening side. Actual side should be checked
        via ocr and set as final value: this whole process is part of _place method.

        Returns:
            "left" if monkey is on right, "right" if on left, "middle" if close to midpoint.
        """
        if self._pos_x > 0.439:
            return "left"
        elif self._pos_x < 0.428:
            return "right"
        else:
            return "middle"

    def _update_panel_position(self, new_x: float) -> bool:
        if new_x > 0.439:
            self._panel_pos = "left"
            return True
        elif new_x < 0.428:
            self._panel_pos = "right"
            return True
        else:
            if ocr.strong_delta_check("Sell", get_text("ingame", "right_panel_sell_location"), OCR_READER):
                self._panel_pos = "right"
                return True
            elif ocr.strong_delta_check("Sell", get_text("ingame", "left_panel_sell_location"), OCR_READER):
                self._panel_pos = "left"
                return True

        return False

    def _check_init_values(self) -> None:
        """Checks the validity of name, pos_x and pos_y values during initialization.

        If at least one value is invalid, calls for _error method.
        """
        init_check: list[str | float] = ["-1", -1, -1]

        if self._name in Monkey._MONKEY_NAMES or self._name in Monkey._MONKEY_SPECIAL_NAMES:
            init_check[0] = self._name
        if 0.0141 <= self._pos_x <= 0.8567:
            init_check[1] = self._pos_x
        if 0.02593 <= self._pos_y <= 0.9731:
            init_check[2] = self._pos_y

        if "-1" in init_check:
            self._error("init", init_check)

    def _get_hotkey(self) -> Key | str:
        """Returns keyboard hotkey of current monkey.

        Returns:
            Corresponding pynput.keyboard Key or a string value. If no key-like value can be returned,
                returns False.
        """
        match self._name.lower():
            # Hero
            case "hero":
                return hotkeys["hero"]
            # Primary
            case "dart":
                return hotkeys["dart monkey"]
            case "boomer":
                return hotkeys["boomerang monkey"]
            case "bomb":
                return hotkeys["bomb shooter"]
            case "tack":
                return hotkeys["tack shooter"]
            case "ice":
                return hotkeys["ice monkey"]
            case "glue":
                return hotkeys["glue gunner"]
            case "desperado":
                return hotkeys["desperado"]
            # Military
            case "sniper":
                return hotkeys["sniper monkey"]
            case "sub":
                return hotkeys["monkey sub"]
            case "boat":
                return hotkeys["monkey buccaneer"]
            case "ace" | "ace_wing":
                return hotkeys["monkey ace"]
            case "heli":
                return hotkeys["heli pilot"]
            case "mortar":
                return hotkeys["mortar monkey"]
            case "dartling":
                return hotkeys["dartling gunner"]
            # Magic
            case "wizard":
                return hotkeys["wizard monkey"]
            case "super":
                return hotkeys["super monkey"]
            case "ninja":
                return hotkeys["ninja monkey"]
            case "alch":
                return hotkeys["alchemist"]
            case "druid":
                return hotkeys["druid"]
            case "mermonkey":
                return hotkeys["mermonkey"]
            case "skywarden":
                return hotkeys["skywarden"]
            # Support
            case "farm":
                return hotkeys["banana farm"]
            case "spike":
                return hotkeys["spike factory"]
            case "village":
                return hotkeys["monkey village"]
            case "engineer":
                return hotkeys["engineer monkey"]
            case "beast":
                return hotkeys["beast handler"]
            case "scrapper":
                return hotkeys["bloonscrapper"]

        cprint("HOTKEY NOT FOUND")
        return "Error"

    def _basic_monkey_targeting(self) -> str | None:
        """Defines default targeting behavior of monkey.

        Returns:
            Targeting option string or None if monkey has no targeting options.
        """
        match self._name:
            case "heli":
                return "follow"  # this value is used internally: bot sets heli to "lock" targeting immediately after
            case "ace" | "ace_wing":
                return "circle"
            case "mortar":
                return None
            case "dartling":
                return "normal"
            case "spike":
                return "normal"
            case "farm":
                return None
            case _:
                return "first"

        return None

    def _normal_targeting(self, current: str | None, target: str) -> str | tuple[str, str]:
        """Set targeting for monkey under normal targeting rules.

        Most monkeys have the basic 4 targeting choices: first, last, close, and strong.
        This method handles targeting change for such cases.

        Args:
            current: Current targeting priority as a string.
            target: New targeting priority.

        Returns:
            "OK" string if targeting change was successful.
            name, target: If problems were encountered, return monkey's name and target string.
        """
        match target:
            case "first":
                if current == "last":
                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
                elif current == "strong":
                    kb_mouse.kb_input(hotkeys["target change"], 1)
                elif current == "close":
                    kb_mouse.kb_input(hotkeys["target change"], 2)
            case "last":
                if current == "first":
                    kb_mouse.kb_input(hotkeys["target change"], 1)
                elif current == "strong":
                    kb_mouse.kb_input(hotkeys["target change"], 2)
                elif current == "close":
                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
            case "close":
                if current == "first":
                    kb_mouse.kb_input(hotkeys["target reverse"], 2)
                elif current == "strong":
                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
                elif current == "last":
                    kb_mouse.kb_input(hotkeys["target change"], 1)
            case "strong":
                if current == "first":
                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
                elif current == "last":
                    kb_mouse.kb_input(hotkeys["target change"], 2)
                elif current == "close":
                    kb_mouse.kb_input(hotkeys["target change"], 1)
            case _:
                return self._name, target

        return "OK"

    def _change_target_special(self, s: str | int, x: float | None = None, y: float | None = None) -> None:
        """Similar to actual special method, but is only called under _change_target and _place methods.

        Args:
            s: Special ability, either 1 (most common) or 2. Can also pass strings "1" or "2".
            x: If targetable ability, its x-coordinate. Default value is None.
            y: If targetable ability, its y-coordinate. Default value is None.
        """
        if s not in {1, 2, "1", "2"}:
            cprint('Wrong input value on special ability; use 1/"1" or 2/"2"')
            return

        kb_mouse.kb_input(hotkeys["special " + str(s)])
        if x is not None and y is not None:
            kb_mouse.click((x, y), shifted=True)

    def _change_target(
        self,
        target: str,
        x: float | None = None,
        y: float | None = None,
        cpos: tuple[float, float] | None = None,
    ) -> str | tuple[str, str]:
        """Changes monkey's (not hero's) targeting.
        Standard (first, last, close, strong) and non-standard cases have been accounted for, even those unlocking
        after specific upgrades.

        If monkey position has changed after initial placement (Geared/Sanctuary), use cpos to update current position.

        Args:
            target: New targeting priority.
            x: If targeting priority needs coordinates (e.g. dartling/heli), its x-coordinate. Default value is None.
            y: If targeting priority needs coordinates (e.g. dartling/heli), its y-coordinate. Default value is None.
            cpos: If monkey's current coordinate position has changed, update it. Default value is None.

        Returns:
            normal_targeting(current, target) value if targeting falls under that category,
            "OK" string if any other targeting change was successful.
            name, target: If problems were encountered, return monkey's name and target string as a tuple.
        """
        current = self._targeting
        if current == target:
            cprint(f"Already set to '{target.capitalize()}'.")
            kb_mouse.press_esc()
            return "OK"

        if cpos is not None:
            self._pos_x = cpos[0]
            self._pos_y = cpos[1]
        kb_mouse.click((self._pos_x, self._pos_y), shifted=True)
        if cpos is not None:
            self._update_panel_position(cpos[0])

        if self._name == "sniper" and self._targeting == "elite" and not Monkey._elite_sniper:
            self._targeting = "first"

        match self._name:
            case "farm":
                return self._name, target
            case "sniper":
                if Monkey._elite_sniper:
                    match target:
                        case "first":
                            match current:
                                case "last":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                case "strong":
                                    kb_mouse.kb_input(hotkeys["target change"], 2)
                                case "close":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 2)
                                case "elite":
                                    kb_mouse.kb_input(hotkeys["target change"], 1)
                        case "last":
                            match current:
                                case "first":
                                    kb_mouse.kb_input(hotkeys["target change"], 1)
                                case "strong":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 2)
                                case "close":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                case "elite":
                                    kb_mouse.kb_input(hotkeys["target change"], 2)
                        case "close":
                            match current:
                                case "first":
                                    kb_mouse.kb_input(hotkeys["target change"], 2)
                                case "strong":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                case "last":
                                    kb_mouse.kb_input(hotkeys["target change"], 1)
                                case "elite":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 2)
                        case "strong":
                            match current:
                                case "first":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 2)
                                case "last":
                                    kb_mouse.kb_input(hotkeys["target change"], 2)
                                case "close":
                                    kb_mouse.kb_input(hotkeys["target change"], 1)
                                case "elite":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
                        case "elite":
                            match current:
                                case "first":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                case "strong":
                                    kb_mouse.kb_input(hotkeys["target change"], 1)
                                case "last":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 2)
                                case "close":
                                    kb_mouse.kb_input(hotkeys["target change"], 2)
                        case _:
                            return self._name, target
                else:
                    return self._normal_targeting(current, target)
            case "heli":  # follow is used as base value. You can't switch to "follow" or "patrol points".
                match target:
                    case "lock":
                        match current:
                            case "follow":
                                kb_mouse.kb_input(hotkeys["target change"], 1)
                                if x is not None and y is not None:  # allows locking in place without new coordinates.
                                    self._change_target_special(1, x, y)
                            case "pursuit":
                                kb_mouse.kb_input(hotkeys["target change"], 2)
                                if x is not None and y is not None:
                                    self._change_target_special(1, x, y)
                    case "pursuit":
                        match current:
                            case "follow":
                                kb_mouse.kb_input(hotkeys["target reverse"], 1)
                            case "lock":
                                kb_mouse.kb_input(hotkeys["target reverse"], 2)
                    case _:
                        return self._name, target
            case "ace":
                if int(self._upgrade_path[4]) >= 2:
                    if Monkey._wingmonkey:
                        match target:
                            case "circle":
                                match current:
                                    case "infinite":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                                    case "eight":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 2)
                                    case "wingmonkey":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                                    case "centered":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 3)
                            case "infinite":
                                match current:
                                    case "circle":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                                    case "eight":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                    case "wingmonkey":
                                        kb_mouse.kb_input(hotkeys["target change"], 2)
                                    case "centered":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 2)
                            case "eight":
                                match current:
                                    case "circle":
                                        kb_mouse.kb_input(hotkeys["target change"], 2)
                                    case "infinite":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                                    case "wingmonkey":
                                        kb_mouse.kb_input(hotkeys["target change"], 3)
                                    case "centered":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 1)
                            case "wingmonkey":
                                match current:
                                    case "circle":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                    case "infinite":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 2)
                                    case "eight":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 3)
                                    case "centered":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                            case "centered":
                                match current:
                                    case "circle":
                                        kb_mouse.kb_input(hotkeys["target change"], 3)
                                    case "eight":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                                    case "infinite":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                                    case "wingmonkey":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 1)
                            case _:
                                return self._name, target
                    else:
                        match target:
                            case "circle":
                                match current:
                                    case "infinite":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                    case "eight":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 2)
                                    case "centered":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                            case "infinite":
                                match current:
                                    case "circle":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                                    case "eight":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                    case "entered":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 2)
                            case "eight":
                                match current:
                                    case "circle":
                                        kb_mouse.kb_input(hotkeys["target change"], 2)
                                    case "infinite":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                                    case "centered":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 1)
                            case "centered":
                                match current:
                                    case "circle":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                                    case "eight":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                    case "infinite":
                                        kb_mouse.kb_input(hotkeys["target change"], 2)
                            case _:
                                return self._name, target
                else:
                    if Monkey._wingmonkey:
                        match target:
                            case "circle":
                                match current:
                                    case "infinite":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                    case "eight":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 2)
                                    case "wingmonkey":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                            case "infinite":
                                match current:
                                    case "circle":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                                    case "eight":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                    case "wingmonkey":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 2)
                            case "eight":
                                match current:
                                    case "circle":
                                        kb_mouse.kb_input(hotkeys["target change"], 2)
                                    case "infinite":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                                    case "wingmonkey":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 1)
                            case "wingmonkey":
                                match current:
                                    case "circle":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                    case "eight":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                                    case "infinite":
                                        kb_mouse.kb_input(hotkeys["target change"], 2)
                            case _:
                                return self._name, target
                    else:
                        match target:
                            case "circle":
                                match current:
                                    case "infinite":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                    case "eight":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                            case "infinite":
                                match current:
                                    case "circle":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                                    case "eight":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 1)
                            case "eight":
                                match current:
                                    case "circle":
                                        kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                    case "infinite":
                                        kb_mouse.kb_input(hotkeys["target change"], 1)
                            case _:
                                return self._name, target
            case "mortar":  # with mortar, you need to always use special(1, x, y) as mortars cannot use targeting.
                cprint("Use special(1, x, y) instead.")
                return "OK"
            case "dartling":
                match target:
                    case (
                        "locked"
                    ):  # after changing to "locked", you must use special(1, x, y) instead to change target.
                        match current:
                            case "normal":
                                kb_mouse.kb_input(hotkeys["target change"], 1)
                                self._change_target_special(1, x, y)
                            case "independent":
                                kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                self._change_target_special(1, x, y)
                    case "independent":
                        match current:
                            case "normal":
                                kb_mouse.kb_input(hotkeys["target reverse"], 1)
                            case "locked":
                                kb_mouse.kb_input(hotkeys["target change"], 1)
                    case _:
                        return self._name, target
            case "skywarden":
                if int(self._upgrade_path[2]) >= 2:
                    match target:
                        case "first":
                            match current:
                                case "last":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                case "close":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 2)
                                case "strong":
                                    kb_mouse.kb_input(hotkeys["target change"], 1)
                                case "target":
                                    kb_mouse.kb_input(hotkeys["target change"], 2)
                        case "last":
                            match current:
                                case "first":
                                    kb_mouse.kb_input(hotkeys["target change"], 1)
                                case "strong":
                                    kb_mouse.kb_input(hotkeys["target change"], 2)
                                case "close":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                case "target":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 2)
                        case "close":
                            match current:
                                case "first":
                                    kb_mouse.kb_input(hotkeys["target change"], 2)
                                case "strong":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 2)
                                case "last":
                                    kb_mouse.kb_input(hotkeys["target change"], 1)
                                case "target":
                                    kb_mouse.kb_input(hotkeys["target change"], 1)
                        case "strong":
                            match current:
                                case "first":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                case "last":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 2)
                                case "close":
                                    kb_mouse.kb_input(hotkeys["target change"], 2)
                                case "target":
                                    kb_mouse.kb_input(hotkeys["target change"], 1)
                        case "target":
                            match current:
                                case "first":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 2)
                                    if x is not None and y is not None:
                                        self._change_target_special(1, x, y)
                                case "strong":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                    if x is not None and y is not None:
                                        self._change_target_special(1, x, y)
                                case "last":
                                    kb_mouse.kb_input(hotkeys["target change"], 2)
                                    if x is not None and y is not None:
                                        self._change_target_special(1, x, y)
                                case "close":
                                    kb_mouse.kb_input(hotkeys["target change"], 1)
                                    if x is not None and y is not None:
                                        self._change_target_special(1, x, y)
                        case _:
                            return self._name, target
            case "spike":
                match target:
                    case "normal":
                        match current:
                            case "close":
                                kb_mouse.kb_input(hotkeys["target reverse"], 1)
                            case "smart":
                                kb_mouse.kb_input(hotkeys["target reverse"], 2)
                            case "set":
                                kb_mouse.kb_input(hotkeys["target change"], 2)
                            case "automatic":
                                kb_mouse.kb_input(hotkeys["target change"], 1)
                    case "close":
                        match current:
                            case "normal":
                                kb_mouse.kb_input(hotkeys["target change"], 1)
                            case "smart":
                                kb_mouse.kb_input(hotkeys["target reverse"], 1)
                            case "set":
                                kb_mouse.kb_input(hotkeys["target reverse"], 2)
                            case "automatic":
                                kb_mouse.kb_input(hotkeys["target change"], 2)
                    case "set":
                        match current:
                            case "normal":
                                kb_mouse.kb_input(hotkeys["target reverse"], 2)
                            case "close":
                                kb_mouse.kb_input(hotkeys["target change"], 2)
                            case "smart":
                                kb_mouse.kb_input(hotkeys["target change"], 1)
                            case "automatic":
                                kb_mouse.kb_input(hotkeys["target reverse"], 1)
                        if x is not None and y is not None and current in {"normal", "close", "smart" ", automatic"}:
                            self._change_target_special(1, x, y)
                    case "smart":
                        match current:
                            case "close":
                                kb_mouse.kb_input(hotkeys["target change"], 1)
                            case "set":
                                kb_mouse.kb_input(hotkeys["target reverse"], 1)
                            case "normal":
                                kb_mouse.kb_input(hotkeys["target change"], 2)
                            case "automatic":
                                kb_mouse.kb_input(hotkeys["target reverse"], 2)
                    case "automatic":
                        match current:
                            case "close":
                                kb_mouse.kb_input(hotkeys["target reverse"], 2)
                            case "set":
                                kb_mouse.kb_input(hotkeys["target change"], 1)
                            case "normal":
                                kb_mouse.kb_input(hotkeys["target reverse"], 1)
                            case "smart":
                                kb_mouse.kb_input(hotkeys["target change"], 2)
                    case _:
                        return self._name, target
            case "scrapper":
                if int(self._upgrade_path[4]) >= 3:  # "patrol points" is disabled for bloonscrapper x-x-3+ upgrades
                    match target:
                        case "first":
                            match current:
                                case "last":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                case "strong":
                                    kb_mouse.kb_input(hotkeys["target change"], 1)
                                case "close":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 2)
                        case "last":
                            match current:
                                case "first":
                                    kb_mouse.kb_input(hotkeys["target change"], 1)
                                case "strong":
                                    kb_mouse.kb_input(hotkeys["target change"], 2)
                                case "close":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
                        case "close":
                            match current:
                                case "first":
                                    kb_mouse.kb_input(hotkeys["target change"], 2)
                                case "strong":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 2)
                                case "last":
                                    kb_mouse.kb_input(hotkeys["target change"], 1)
                        case "strong":
                            match current:
                                case "first":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 1)
                                case "last":
                                    kb_mouse.kb_input(hotkeys["target reverse"], 2)
                                case "close":
                                    kb_mouse.kb_input(hotkeys["target change"], 2)
                else:
                    return self._normal_targeting(current, target)
            case _:
                return self._normal_targeting(current, target)

        return "OK"

    def _update_auto_target_paths(self, upg_path: str, path_index: int) -> None:
        """Checks if new crosspath updates the targeting priority automatically and if so, updates targeting value.

        For some monkeys, like ace, if you do upgrade x-x-1 -> x-x-2, it unlocks a new targeting priority (centered
        path in this case) which is automatically set as current targeting priority. This method will check such cases
        and handles the updating of current attributes for bot as well.

        This method is only called inside self._do_upgrades.

        Args:
            upg_path: Current update path after upgrading.
            path_index: Which path was updated: 0 for top, 1 for middle, 2 for bottom.
        """
        u: str = upg_path
        i: int = path_index
        if self._name == "ace" and i == 2 and int(u[2 * i]) == 2:
            self._targeting = "centered"
        elif self._name == "heli" and i == 0 and int(u[2 * i]) == 2:
            self._targeting = "pursuit"
        elif self._name == "sniper" and i == 1 and int(u[2 * i]) == 5:
            self._targeting = "elite"
            Monkey._elite_sniper = True

    def _do_upgrades(self, upgrade_list: list[str], cpos: tuple[float, float] | None = None) -> None:
        """Handles the choosing of correct upgrade path and verifies the process.

        Upgrades monkey by first checking current upgrade path, then matching it to next upgrade and choosing correct
        upgrade by comparing differing values. Upgrades are passed as a list of strings which allows multiple upgrades
        with one target method call.

        If monkey position has changed after initial placement (Geared/Sanctuary), use cpos to point current position.

        Args:
            upgrade_list: List of upgrade path strings.
            cpos: If monkey's current coordinate position has changed, update it. Default value is None.
        """
        PauseControl.pause_bot()

        CHECK_TIMELIMIT: int = 15
        paths = ("upgrade top", "upgrade mid", "upgrade bot")
        start = time.time()
        counter: int = 0

        if cpos is not None:
            self._pos_x = cpos[0]
            self._pos_y = cpos[1]
        kb_mouse.click((self._pos_x, self._pos_y), shifted=True)
        if cpos is not None:
            self._update_panel_position(cpos[0])

        if self._panel_pos == "right":
            while not ocr.strong_delta_check("Sell", get_text("ingame", "right_panel_sell_location"), OCR_READER):
                if time.time() - start > CHECK_TIMELIMIT:
                    _maindata.maindata["internal"]["defeat_status"] = True
                    cprint("Failed to find the upgradeable monkey.")
                    return
                if counter == 3:
                    kb_mouse.click((self._pos_x, self._pos_y), shifted=True)
                    if cpos is not None:
                        self._update_panel_position(cpos[0])
                    counter = 0
                time.sleep(0.1)
                counter += 1
        elif self._panel_pos == "left":
            while not ocr.strong_delta_check("Sell", get_text("ingame", "left_panel_sell_location"), OCR_READER):
                if time.time() - start > CHECK_TIMELIMIT:
                    _maindata.maindata["internal"]["defeat_status"] = True
                    cprint("Failed to find the upgradeable monkey.")
                    return
                if counter == 3:
                    kb_mouse.click((self._pos_x, self._pos_y), shifted=True)
                    if cpos is not None:
                        self._update_panel_position(cpos[0])
                    counter = 0
                time.sleep(0.1)
                counter += 1

        for upg in upgrade_list:
            u = self._upgrade_path
            cprint(f"Upgrading {u} {self._name.capitalize()} to {upg}...", end=" ")
            for i in range(0, 3):
                if int(u[2 * i]) != int(upg[2 * i]):
                    self._select_upgrade(upg, paths[i])
                    if _maindata.maindata["internal"]["defeat_status"]:
                        return
                    self._update_auto_target_paths(upg, i)
                    break
        kb_mouse.press_esc()

    def _select_upgrade(self, upg: str, button: str) -> None:
        """Calls upgrading method with correct coordinate and path inputs.

        After upgrade path is verified, _check_upgrade gets passed with coordinates that correspond to current upgrade
        text boxes: one for left panel and one for right.

        Args:
            upg: Current upgrade path string/the upgrade we want to buy for our monkey.
            button: Upgrade button, either for top, mid or bottom path.
        """
        match button:
            case "upgrade top":
                self._check_upgrade(
                    upg,
                    button,
                    get_text("ingame", "top_upg_current_leftwindow"),
                    get_text("ingame", "top_upg_current_rightwindow"),
                    0,
                )
            case "upgrade mid":
                self._check_upgrade(
                    upg,
                    button,
                    get_text("ingame", "mid_upg_current_leftwindow"),
                    get_text("ingame", "mid_upg_current_rightwindow"),
                    1,
                )
            case "upgrade bot":
                self._check_upgrade(
                    upg,
                    button,
                    get_text("ingame", "bot_upg_current_leftwindow"),
                    get_text("ingame", "bot_upg_current_rightwindow"),
                    2,
                )

    def _check_upgrade(
        self,
        upg: str,
        button: str,
        current_l: tuple[float, float, float, float],
        current_r: tuple[float, float, float, float],
        upg_path: int,
    ) -> None:
        """Keeps trying to upgrade a monkey, then sends confirmation message after a successful attempt.

        Also updates _upgrade_path attribute.

        Implemented with ocr: first finds the current upgrade string, presses upgrade and passes result onto ocr
        function. Ocr will handle the actual matching with corresponding result string that gets read from a json file;
        see ocr.strong_delta_check for more info.

        If monkey is placed on the right side of map, it opens upgrade panel on left. Similarly, if monkey is placed
        on the left side of map, it opens upgrade panel on right. For these reasons, both left and
        right coordinates have to be included for current upgrade.

        Args:
            upg: Next upgrade path for this monkey.
            button: Crosspath button - top, middle or bottom.
            current_l: Current upgrade image location on screen, if the panel opens on the left.
            current_r: Current upgrade image location on screen, if the panel opens on the right.
            upg_path: Integer for upgrade path: 0 = top, 1 = middle, 2 = bot. Is necessary for some special monkey
                upgrade paths which ocr needs to identify and handle separately.
        """
        total_time = times.current_time()
        upgraded: bool = False
        defeat_check: int = 1
        levelup_check: int = 1
        c_path: str = self._upgrade_path

        match upg_path:
            case 0:
                upg_match = self._name + " " + str(int(c_path[0]) + 1) + "-x-x"
            case 1:
                upg_match = self._name + " x-" + str(int(c_path[2]) + 1) + "-x"
            case 2:
                upg_match = self._name + " x-x-" + str(int(c_path[4]) + 1)

        while not upgraded:
            if levelup_check == Rounds.LEVEL_UP_CHECK_FREQUENCY:
                kb_mouse.click((0.9994791666667, 0), shifted=True)
                levelup_check = 0

            levelup_check += 1
            if defeat_check > Rounds.DEFEAT_CHECK_FREQUENCY:
                defeat_check = 1
            if Rounds.defeat_check(total_time, defeat_check, Rounds.DEFEAT_CHECK_FREQUENCY):
                cprint(f"**Failed to upgrade {self._name.capitalize()}**")
                kb_mouse.press_esc()  # close the upgrade panel if still open
                return
            defeat_check += 1

            if _maindata.debug_all() and times.current_time() - total_time > _maindata.debug_get_timelimit():
                dprint(f"[Debug] Failed to upgrade {self._name.capitalize()} at ({self._pos_x}, {self._pos_y})")
                dprint("This should NOT happen for an already placed tower in sandbox mode -> force defeat")
                _maindata.maindata["internal"]["defeat_status"] = True
                return

            kb_mouse.kb_input(hotkeys[button])
            if self._name == "super" and re.search("^4-[0-2]-0$|^4-0-[0-2]$|^5-[0-2]-0$|^5-0-[0-2]$", upg) is not None:
                kb_mouse.kb_input(Key.enter)  # if upgrade is Sun Temple/True Sun God, press Enter to confirm it

            for _ in range(_maindata.maindata["bot_vars"]["upg_verify_limit"]):
                if self._panel_pos == "right":
                    if ocr.strong_delta_check(
                        "_upgrade_", (current_r[0], current_r[1], current_r[2], current_r[3]), OCR_READER, upg_match
                    ):
                        upgraded = True
                elif self._panel_pos == "left":
                    if ocr.strong_delta_check(
                        "_upgrade_", (current_l[0], current_l[1], current_l[2], current_l[3]), OCR_READER, upg_match
                    ):
                        upgraded = True

                if upgraded:
                    if not OcrValues._log_ocr_deltas:
                        cprint("Upgraded.")
                    self._upgrade_path = upg
                    return

    def _place(self) -> None:
        """Places a monkey to an in-game location.

        Checks if it's been placed at that location and if not, keeps trying until it succeeds: this helps a lot with
        placements as user no longer needs to time monkey placement and can instead queue them in advance.

        However, user should not attempt to create a new Monkey too early in advance, as this method will naturally
        ignore any other calls until it succeeds. This could potentially skip over a round or multiple, and ruin
        your current plan execution. Rather, you should create a Monkey if you know you it can be affored soon,
        preferably during the same round you call it, or in some cases, the next round - but not any further!

        This method also updates upgrade panel position to "left" or "right" if it was "middle", to remove any
        ambiguity and need to handle this value separately under other methods.
        """
        if _maindata.maindata["internal"]["defeat_status"]:  # don't put debug_pos flag here
            return

        total_time = times.current_time()
        placed: bool = False
        first_check: bool = True
        defeat_check: int = 1
        levelup_check: int = 1
        i: int = 0

        cprint(f"Placing {self._name.capitalize()}...", end=" ")
        while not placed:
            if OcrValues._log_ocr_deltas or not self._placement_check:
                kb_mouse.click((0.5, 0), shifted=True)
                kb_mouse.kb_input(self._get_hotkey())
                kb_mouse.click((self._pos_x, self._pos_y), clicks=1, shifted=True)
                cprint(f"{self._name.capitalize()} placed.")
                return

            PauseControl.pause_bot()

            if levelup_check == Rounds.LEVEL_UP_CHECK_FREQUENCY:
                kb_mouse.click((0.9994791666667, 0), shifted=True)
                levelup_check = 0
            levelup_check += 1

            if defeat_check > Rounds.DEFEAT_CHECK_FREQUENCY:
                defeat_check = 1
            if Rounds.defeat_check(total_time, defeat_check, Rounds.DEFEAT_CHECK_FREQUENCY):
                cprint(f"**Failed to place {self._name.capitalize()}**")
                return
            defeat_check += 1

            if _maindata.debug_all() and times.current_time() - total_time > _maindata.debug_get_timelimit():
                dprint(f"[Debug] Failed to place {self._name.capitalize()} at ({self._pos_x}, {self._pos_y})")
                return

            if self._placement_mode == self.PlacementMode.OFFSET:
                kb_mouse.kb_input(self._get_hotkey())
                if first_check:  # don't use offset on first click
                    kb_mouse.click((self._pos_x, self._pos_y), clicks=2, shifted=True)
                else:
                    if i == 0:
                        cprint("")
                    offsets = self.CLICK_OFFSETS[i]
                    cprint(f"- offset ({offsets[0]}, {offsets[1]})")
                    kb_mouse.click((self._pos_x, self._pos_y), clicks=2, shifted=True, offset=offsets)
            else:  # elif self._placement_mode == self.PlacementMode.DEFAULT:
                if first_check:
                    first_check = False
                    kb_mouse.kb_input(self._get_hotkey())
                    kb_mouse.click((self._pos_x, self._pos_y), clicks=2, shifted=True)
                else:
                    kb_mouse.click((0.999, 0), shifted=True)  # deselect hovered monkey
                    kb_mouse.click((self._pos_x, self._pos_y), shifted=True)
            time.sleep(0.2)

            match self._panel_pos:
                case "right":
                    if ocr.strong_delta_check("Sell", get_text("ingame", "right_panel_sell_location"), OCR_READER):
                        placed = True
                case "left":
                    if ocr.strong_delta_check("Sell", get_text("ingame", "left_panel_sell_location"), OCR_READER):
                        placed = True
                case "middle":
                    if self._update_panel_position(self._pos_x):
                        placed = True

            if placed:
                if self._name == "heli":  # set targeting to "lock" and move heli on top of placement location
                    kb_mouse.kb_input(hotkeys["target change"], 1)
                    self._change_target_special(1, self._pos_x, self._pos_y)
                    self._targeting = "lock"
                if not Monkey._wingmonkey and self._name == "ace_wing":
                    Monkey._wingmonkey = True  # detect and account for "wingmonkey" mk if name "ace_wing" is used.
                kb_mouse.press_esc()
                cprint(f"{self._name.capitalize()} placed.")
                return

            if self._placement_mode == self.PlacementMode.OFFSET:
                if not first_check and i < self.CLICK_OFFLEN - 1:
                    # don't increase i on first check, otherwise index 0 is skipped
                    i += 1
                else:
                    i = 0

                first_check = False

            # previous "if first_check" and this combined should prevent erroneous placement loop if a lag spike occurs
            # after placing a tower, but bot fails to verify the placement
            # it also serves as the 'get tower and place it' loop after first attempt.
            if self._placement_mode == self.PlacementMode.DEFAULT:
                # clicking monkey hotkey will also close currently opened upg panel
                kb_mouse.kb_input(self._get_hotkey())
                kb_mouse.click((self._pos_x, self._pos_y), shifted=True)

    def special(
        self,
        s: str | int,
        x: float | None = None,
        y: float | None = None,
        cpos: tuple[float, float] | None = None,
    ) -> None:
        """Uses special target button of current monkey and sets possible target location, if necessary.

        Examples: Almost all targetable/behaviour changing abilities:
            heroes: ezili totem, geraldo shop
            monkeys: dartling, mortar, ace direction, heli lock-in, mermonkey mid path, at least
                0-1-4 engineer, beast handler.
        Note that some monkeys have 2 specials. For beast handler in particular, their order depends on which paths you
        ultimately end up choosing.

        If monkey position has changed after initial placement (Geared/Sanctuary), use cpos to update current position.

        Args:
            s: Special ability, either 1 (most common) or 2. Strings "1" or "2" are also valid.
            x: If targetable ability, its x-coordinate. Default value is None.
            y: If targetable ability, its y-coordinate. Default value is None.
            cpos: If monkey's current coordinate position has changed, update it. Default value is None.

        Examples:

            Mortars are very good example of using "special" as they cannot use "target" method.
            >>> mortar = Monkey("mortar", 0.05, 0.52)
            Placing Mortar... Mortar placed.
            >>> mortar.target("any_value", x=0.05, y=0.5)  # points user to "special" instead
            Use special(1, x, y) instead.
            >>> mortar.special(1, x=0.05, y=0.5) # set mortar to shoot on top of itself
            Mortar special 1 used.

            As default value for special is 1, you can leave it out unless you need 2. special. However, if you include
            the special type, you don't need to mention x and y explicitly, just make sure they are in right positions.
            >>> mortar.special(1, x=0.2, y=0.25)
            Mortar special 1 used.
            >>> mortar.special(x=0.2, y=0.25) # identical to above one in functionality
            Mortar special 1 used.
            >>> mortar.special(1, 0.2, 0.25) # still the same, but x= and y= are not used.
            Mortar special 1 used.

            Some monkeys such as beast handler, have a second special. For beast handler, the special order depends on
            unlocked paths so pay attention to them.
            >>> beast = Monkey("beast", 0.1, 0.5)
            Placing Beast... Beast placed.
            >>> beast.upgrade(["0-0-1"])
            Upgrading 0-0-0 Beast to 0-0-1... Upgraded.
            >>> mermonkey = Monkey("mermonkey", 0.2, 0.5) # create a 5-x-x mermonkey to place handler bottom path
            Placing Mermonkey... Mermonkey placed.
            >>> mermonkey.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "5-0-0"])
            Upgrading 0-0-0 Mermonkey to 1-0-0... Upgraded.
            Upgrading 1-0-0 Mermonkey to 2-0-0... Upgraded.
            Upgrading 2-0-0 Mermonkey to 3-0-0... Upgraded.
            Upgrading 3-0-0 Mermonkey to 4-0-0... Upgraded.
            Upgrading 4-0-0 Mermonkey to 5-0-0... Upgraded.
            >>> beast.upgrade(["1-0-1"])
            Upgrading 0-0-1 Beast to 1-0-1... Upgraded.
            >>> beast.special(1, x=0.19, y=0.41)  # this refers to bottom path handler
            Beast special 1 used.
            >>> beast.special(2, x=0.2, y=0.63)  # this refers to top path handler
            Beast special 2 used.

                ...but...

            >>> beast2 = Monkey("beast", 0.15, 0.5)
            Placing Beast... Beast placed.
            >>> beast2.upgrade(["0-1-0"])
            Upgrading 0-0-0 Beast to 0-1-0... Upgraded.
            >>> beast2.special(2, x=0.25, y=0.6)  # 2 refers to middle path, for now...
            Beast special 2 used.
            >>> beast2.upgrade(["1-1-0"])
            Upgrading 0-1-0 Beast to 1-1-0... Upgraded.
            >>> beast2.special(1, x=0.25, y=0.65) # but now 1 refers to middle path!
            Beast special 1 used.
            >>> beast2.special(2, x=0.25, y=0.7)  # and 2 to top path!
            Beast special 2 used.

            For some monkeys, like dartling or heli, you need to first change targeting to something where location can
            be used. The good things is, you can pass "target" a location value.
            >>> dartling = Monkey("dartling", 0.1, 0.65) # base targeting is "normal"
            Placing Dartling... Dartling placed.
            >>> dartling.target("locked", x=0.1, y=0.0) # set dartling to "locked" and to point straight up
            Dartling targeting set to 'locked'.

            And now you can change dartling targeting by calling calling special.
            >>> dartling.special(1, x=0.0, y=0.5)   # set dartling to point left; must have set target to "locked"!
            Dartling special 1 used.
            >>> dartling.special(1, x=0.15, y=1.0) # set dartling to point straight down
            Dartling special 1 used.

            Different monkeys have (obviously) different functions when "special" is called: for heli, it can
            relocate heli with status "lock", for ace it will reverse flying direction, for 0-1-4+ engineer it can be
            used to relocate bloon/XXXL trap, etc.

            Finally, if your monkey has changed its position from original (maybe you're playing Geared or Sanctuary
            maps), you can add additional cpos argument to update position. Remember that cpos updates the monkey
            location, not the target location!
            >>> mortar2 = Monkey("mortar", 0.05, 0.75)
            Placing Mortar... Mortar placed.
            >>> mortar2.special(1, x=0.25, y=0.25)    # this refers to previous monkey location (0.05, 0.75)
            Mortar special 1 used.
            >>> mortar2.special(1, x=0.4, y=0.25)  # mortar target set to (0.4, 0.25), monkey location still (0.5, 0.5)
            Mortar special 1 used.

            The following would update both monkey location (to (0.3, 0.85)) and mortar target location (to (0.3, 0.3))
            But it points to no monkey: avoid empty monkey pointers as bot is likely to get stuck in situations like
            these. Unlike "target" or "upgrade", special doesn't verify that actual monkey exists at cpos, or that
            ability can be even used.
            __
            >>>
                mortar2.special(1, x=0.3, y=0.3, cpos=(0.3, 0.85)) # points to nothing at (0.3, 0.85)
            >>> mortar2.special(1, x=0.4, y=0.4,  cpos=(0.05, 0.75)) # back to original location
            Mortar special 1 used.
        """
        PauseControl.pause_bot()

        if _maindata.maindata["internal"]["defeat_status"] or _maindata.debug_pos():
            return
        elif s not in (1, 2, "1", "2"):
            cprint("Wrong input value on special ability; use 1 or 2")
            return

        # current position click; used on monkey-moving maps like Geared/Sanctuary. Updates new coordinates to monkey.
        if cpos is not None:
            self._pos_x = cpos[0]
            self._pos_y = cpos[1]
        kb_mouse.click((self._pos_x, self._pos_y), shifted=True)
        if cpos is not None:
            self._update_panel_position(cpos[0])

        kb_mouse.kb_input(hotkeys["special " + str(s)])
        if x is not None and y is not None:
            kb_mouse.click((x, y), shifted=True)
        kb_mouse.press_esc()
        cprint(f"{self._name.capitalize()} special {s} used.")

    def sell(self, cpos: tuple[float, float] | None = None) -> None:
        """Sells this monkey.

        Doesn't actually delete the bot monkey object so please don't refer to it afterwards - unless you've created a
        new monkey and stored it in same variable.

        Args:
            cpos: If monkey's current coordinate position has changed, update it. Default value is None.

        Examples
        --
        >>> wizard = Monkey("wizard", 0.1, 0.85)
        Placing Wizard... Wizard placed.
        >>> mermonkey = Monkey("mermonkey", 0.2, 0.85)
        Placing Mermonkey... Mermonkey placed.
        >>> wizard.sell()
        Wizard sold!
        >>> mermonkey.sell()
        Mermonkey sold!

        You can store a new monkey in the same variable and even place it in the same location as previous one - just
        ensure it has been sold
        >>> boomerang = Monkey("boomer", 0.1, 0.85)
        Placing Boomer... Boomer placed.
        >>> boomerang.sell()
        Boomer sold!
        >>> boomerang = Monkey("boomer", 0.1, 0.85)
        Placing Boomer... Boomer placed.
        >>> boomerang.sell()
        Boomer sold!
        """
        PauseControl.pause_bot()

        if _maindata.maindata["internal"]["defeat_status"]:  # don't put debug_pos flag here
            return

        if cpos is not None:
            self._pos_x = cpos[0]
            self._pos_y = cpos[1]
        kb_mouse.click((self._pos_x, self._pos_y), shifted=True)
        time.sleep(0.3)

        kb_mouse.kb_input(hotkeys["sell"])
        if self._name == "sniper" and int(self._upgrade_path[2]) == 5:
            Monkey._elite_sniper = False
        if not OcrValues._log_ocr_deltas:
            cprint(f"{self._name.capitalize()} sold!")

    def target(
        self, set_target: str, x: float | None = None, y: float | None = None, cpos: tuple[float, float] | None = None
    ) -> None:
        """Changes targeting priority of a monkey.

        If monkey is "mortar", use special(1, x, y) instead: mortars don't support "target" command.

        All possible targeting priorities for each monkey are listed under "Targeting options" section below.

        Remember that some priority options become available only after certain upgrades (e.g. "pursuit" on heli);
        there are no checks in place for doing this behaviour, so pay attention to these rare cases.

        If monkey needs coordinate position for its targeting e.g. dartling gun direction, heli position etc., use x
        and y values.

        If monkey position has changed after initial placement (Geared/Sanctuary), use cpos to update current position.

        Args:
            set_target: New targeting priority.
            x: If targeting priority needs coordinates, its x-coordinate. Default value is None.
            y: If targeting priority needs coordinates, its y-coordinate. Default value is None.
            cpos: If monkey's current coordinate position has changed, update it. Default value is None.

        Targeting options
        --
        >>> #
            "heli" {default: "follow"}
                "lock" = Lock In Place
                "pursuit"   # use only for 2+-x-x
        >>>
            "ace" {default: "circle"}
                "circle"
                "infinite" = Figure Infinite
                "eight" = Figure Eight
                "wingmonkey"    # use only if Monkey knowledge enabled
                "centered" = Centered Path  # use only for x-x-3+
        >>>
            "mortar" {default: None} # always use special(1, x= , y=) for targeting
        >>>
            "dartling" {default: "normal"}
                "locked"    # use special(1, x= , y=) to retarget while locked
                "independent" = Target Independent # use only for x-x-4+
        >>>
            "spike" {default: "normal"} # use only for x-x-2+
                "normal"
                "set"
                "close"
                "smart"
                "automatic"
        >>>
            Others {default: "first"}
                "first"
                "close"
                "last"
                "strong"

        Special cases:
        __
        >>>
        "village" has initial value "first"; change targeting only for 5-x-x paths
        "ice" has initial value "first"; change targeting only for x-x-3+ paths
        "tack" has initial value "first"; change targeting only for 5-x-x paths
        "farm" has value None; but you have no need to target these anyway

        Examples:
            Dart monkey has default targeting value "first" so calling it again does nothing.
            >>> dart = Monkey("dart", 0.5, 0.1)
            Placing Dart... Dart placed.
            >>> dart.target("first")  # this does nothing.
            Already set to First.
            >>> dart.target("strong")
            Dart targeting set to 'strong'.

            While most monkeys have the basic targeting options (first, last, close, strong), some have their custom
            ones and some have none. For example, heli has initial targeting mode "lock", but tack has None. For
            monkeys like tack, calling tack.target("first") causes an error and sets current game state as "defeat" to
            prevent problems - similar happens with banana farms, so don't try these.
            >>> heli = Monkey("heli", 0.6, 0.1)
            Placing Heli... Heli placed.
            >>> heli.target("lock")
            Heli targeting set to 'lock'.
            >>> tack = Monkey("tack", 0.6, 0.2)
            Placing Tack... Tack placed.

            Some monkeys get targeting priority unlocked after certain upgrade.

            5-x-x Village
            >>> village = Monkey("village", 0.48, 0.2)
            Placing Village... Village placed.
            >>> village.upgrade(["1-0-0", "2-0-0", "3-0-0", "4-0-0", "5-0-0"])
            Upgrading 0-0-0 Village to 1-0-0... Upgraded.
            Upgrading 1-0-0 Village to 2-0-0... Upgraded.
            Upgrading 2-0-0 Village to 3-0-0... Upgraded.
            Upgrading 3-0-0 Village to 4-0-0... Upgraded.
            Upgrading 4-0-0 Village to 5-0-0... Upgraded.
            >>> village.target("strong")
            Village targeting set to 'strong'.

            x-x-2+ Spike factory
            >>> spike = Monkey("spike", 0.48, 0.3)
            Placing Spike... Spike placed.
            >>> spike.upgrade(["0-0-1", "0-0-2"])
            Upgrading 0-0-0 Spike to 0-0-1... Upgraded.
            Upgrading 0-0-1 Spike to 0-0-2... Upgraded.
            >>> spike.target("smart")
            Spike targeting set to 'smart'.

            x-x-3+ Ice monkey
            >>> ice = Monkey("ice", 0.48, 0.4)
            Placing Ice... Ice placed.
            >>> ice.upgrade(["0-0-1", "0-0-2", "0-0-3"])
            Upgrading 0-0-0 Ice to 0-0-1... Upgraded.
            Upgrading 0-0-1 Ice to 0-0-2... Upgraded.
            Upgrading 0-0-2 Ice to 0-0-3... Upgraded.
            >>> ice.target("close")
            Ice targeting set to 'close'.

            Some monkeys have targeting priorities that also need a position to be set: you can use x and y arguments
            to pinpoint the position.
            >>> dartling = Monkey("dartling", 0.7, 0.2)
            Placing Dartling... Dartling placed.
            >>> dartling.target("locked", x=0.5, y=0.0) # set targeting to "locked" and set location to (0.5, 0.0)
            Dartling targeting set to 'locked'.

            In particular for mortar, you don't use "target" at all, instead always use "special" - check its
            documentation or read the readme text in gui.
            >>> mortar = Monkey("mortar", 0.75, 0.3)
            Placing Mortar... Mortar placed.
            >>> mortar.target("type_something_here", x=0.25, y=0.25) # this will just remind you to call special().
            Use special(1, x, y) instead.
            >>> mortar.special(1, x=0.25, y=0.25)
            Mortar special 1 used.

            The "special" command has also other uses: to move "lock" heli position, change locked dartling direction,
            target other monkey abilities etc. You should use "target" and "special" in sync, as most targetable
            abilities can only be accessed with "special" - and some only with "special" as we saw with mortar.

            Use cpos to update monkey location if it has changed from previous (e.g. map is Geared or Sanctuary).
            Unlike with upgrade command, special uses no ocr and thus can't verify where cpos in pointing to.
            >>> mortar2 = Monkey("mortar", 0.8, 0.2)
            Placing Mortar... Mortar placed.
            >>> glue = Monkey("glue", 0.8, 0.4)
            Placing Glue... Glue placed.
            >>> mortar2.special(1, x=0.5, y=0.5) # this would refer to location (0.8, 0.2)
            Mortar special 1 used.
            >>> mortar2.special(1, x=0.5, y=0.5, cpos=(0.8, 0.4)) # refers to location of glue monkey.
            Mortar special 1 used.
            >>> mortar2.special(1, x=0.5, y=0.5) # cpos updates location so still refers to glue at (0.8, 0.4)
            Mortar special 1 used.
            >>> mortar2.special(1, x=0.1, y=0.8, cpos=(0.8, 0.2)) # finally refers back to mortar2
            Mortar special 1 used.
        """
        PauseControl.pause_bot()

        if _maindata.maindata["internal"]["defeat_status"] or _maindata.debug_pos():
            return

        val = self._change_target(set_target.lower(), x, y, cpos)
        if val != "OK":
            self._error("target", set_target, val)
        else:
            cprint(f"{self._name.capitalize()} targeting set to '{set_target.lower()}'.")
        kb_mouse.press_esc()  # closes currently opened targeting window
        self._targeting = set_target.lower()

    def upgrade(self, set_upg: list[str], cpos: tuple[float, float] | None = None) -> None:
        """Upgrades current monkey.

        Upgrades are passed a list, which allows to queue multiple upgrades in one call. But even if you need just one
        upgrade, you still need to wrap it in a list; see Examples below.

        You need to track the upgrades yourself and do them in order: upgrading a monkey from 0-0-0 to 2-0-0 must be
        done in order 0-0-0 -> 1-0-0 -> 2-0-0. And if you have multiple choices, like with 0-3-2, then you can
        obviously have many different paths to get there; just remember to do upgrades in logical order.

        If monkey position has changed after initial placement (Geared/Sanctuary), use cpos to update current position.

        Args:
            set_upg: List of upgrade path strings. Each string is of form "x-y-z" where

                >at least one of x,y,z is 0 (can do only 1 crosspath),

                >at most one of x,y,z is 5 and one of remaining paths can be at most 2
                (max path is 5, crosspath max is 2).
            cpos: If monkey's current coordinate position has changed, update it. Default value is None.

        Examples:
            For a single upgrade, you still need the list brackets []
            >>> dart = Monkey("dart", 0.6, 0.9)
            Placing Dart... Dart placed.
            >>> dart.upgrade(["1-0-0"])
            Upgrading 0-0-0 Dart to 1-0-0... Upgraded.
            >>> dart.upgrade(["1-1-0", "2-1-0", "2-2-0", "3-2-0"])
            Upgrading 1-0-0 Dart to 1-1-0... Upgraded.
            Upgrading 1-1-0 Dart to 2-1-0... Upgraded.
            Upgrading 2-1-0 Dart to 2-2-0... Upgraded.
            Upgrading 2-2-0 Dart to 3-2-0... Upgraded.

            You can use both ' or " in upgrade strings
            >>> bomb = Monkey("bomb", 0.5, 0.9)
            Placing Bomb... Bomb placed.
            >>> bomb.upgrade(["1-0-0", "1-1-0"])
            Upgrading 0-0-0 Bomb to 1-0-0... Upgraded.
            Upgrading 1-0-0 Bomb to 1-1-0... Upgraded.

            Could also do the first example in one go or spread it under multiple lines: this of course depends on
            whether you need to do other commands in-between upgrades.
            >>> dart2 = Monkey("dart", 0.7, 0.9)
            Placing Dart... Dart placed.
            >>> dart2.upgrade(["1-0-0", "1-1-0", "2-1-0", "2-2-0", "3-2-0"])
            Upgrading 0-0-0 Dart to 1-0-0... Upgraded.
            Upgrading 1-0-0 Dart to 1-1-0... Upgraded.
            Upgrading 1-1-0 Dart to 2-1-0... Upgraded.
            Upgrading 2-1-0 Dart to 2-2-0... Upgraded.
            Upgrading 2-2-0 Dart to 3-2-0... Upgraded.

            *or*

            >>> dart3 = Monkey("dart", 0.75, 0.85)
            Placing Dart... Dart placed.
            >>> dart3.upgrade(["1-0-0", "1-1-0"])
            Upgrading 0-0-0 Dart to 1-0-0... Upgraded.
            Upgrading 1-0-0 Dart to 1-1-0... Upgraded.
            >>> dart3.upgrade(["2-1-0"])
            Upgrading 1-1-0 Dart to 2-1-0... Upgraded.
            >>> dart3.upgrade(["2-2-0", "3-2-0"])
            Upgrading 2-1-0 Dart to 2-2-0... Upgraded.
            Upgrading 2-2-0 Dart to 3-2-0... Upgraded.

            Same as before, but in different order:
            >>> dart4 = Monkey("dart", 0.75, 0.75)
            Placing Dart... Dart placed.
            >>> dart4.upgrade(["0-1-0", "1-1-0"])
            Upgrading 0-0-0 Dart to 0-1-0... Upgraded.
            Upgrading 0-1-0 Dart to 1-1-0... Upgraded.
            >>> dart4.upgrade(["2-1-0", "3-1-0", "3-2-0"])
            Upgrading 1-1-0 Dart to 2-1-0... Upgraded.
            Upgrading 2-1-0 Dart to 3-1-0... Upgraded.
            Upgrading 3-1-0 Dart to 3-2-0... Upgraded.

            Following is *not possible*; you need to include all intermediary paths!

            >>>
                dart.upgrade(["1-0-0", "3-2-0"])

            Fully upgrade an ice monkey in one go to 2-5-0.
            >>> ice = Monkey("ice", 0.5, 0.8)
            Placing Ice... Ice placed.
            >>> ice.upgrade(["1-0-0", "2-0-0", "2-1-0", "2-2-0", "2-3-0", "2-4-0", "2-5-0"])
            Upgrading 0-0-0 Ice to 1-0-0... Upgraded.
            Upgrading 1-0-0 Ice to 2-0-0... Upgraded.
            Upgrading 2-0-0 Ice to 2-1-0... Upgraded.
            Upgrading 2-1-0 Ice to 2-2-0... Upgraded.
            Upgrading 2-2-0 Ice to 2-3-0... Upgraded.
            Upgrading 2-3-0 Ice to 2-4-0... Upgraded.
            Upgrading 2-4-0 Ice to 2-5-0... Upgraded.

            On some specific maps, like Geared or Sanctuary, monkey positions change over time. Bot only knows the
            original/previous location, so you must update this by passing cpos (=current position) argument. After you
            enter new coordinates with cpos, these values are also set as current pos_x and pos_y values. Just be
            careful where you update cpos, as it could point to wrong location and break the upgrading process as ocr
            can't find the correct upgrade string.
            >>> engi = Monkey("engineer", 0.45, 0.9)
            Placing Engineer... Engineer placed.
            >>>
                engi.upgrade(["1-0-0"], cpos=(0.5, 0.9)) # this actually points to previous 1-0-1 bomb

            >>> engi.upgrade(["1-0-0"], cpos=(0.45, 0.9)) # this works as point to right location
            Upgrading 0-0-0 Engineer to 1-0-0... Upgraded.

            >...a round later, engineer monkey has somehow moved to location (0.75, 0.9)...

            >>>
            engi.upgrade(["1-1-0"]) # still refers to location (0.5, 0.9) i.e. the bomb monkey

            >>> engi.upgrade(["1-1-0", "2-1-0"], cpos=(0.45, cpos=0.9))
            Upgrading 1-0-0 Engineer to 1-1-0... Upgraded.
            Upgrading 1-1-0 Engineer to 2-1-0... Upgraded.

            If location hasn't changed since last upgrade, you can leave the cpos argument out. Or you could add them
            anyway even if position has not yet changed, but would like to now current locations clearly after each
            step. You can check the sanctuaryHardChimps.py plan in plans folder for an actual use case of cpos arg.

            Now if map was Geared, for example, then after 8 rounds, a monkey returns to its original position.

            >>> dart.upgrade(["4-2-0"], cpos=(0.75, 0.9))
            Upgrading 3-2-0 Dart to 4-2-0... Upgraded.

            >...dart is in position (0.75, 0.9) and 8 rounds pass...

            >>> dart.upgrade(["5-2-0"]) # this would work as position is the same as it was 8 rounds back.
            Upgrading 4-2-0 Dart to 5-2-0... Upgraded.
        """
        PauseControl.pause_bot()

        if _maindata.maindata["internal"]["defeat_status"] or _maindata.debug_pos():
            return
        elif set_upg != []:
            for upg in set_upg:
                if (
                    re.search(
                        "^[0-5]-[0-2]-0$|^[0-5]-0-[0-2]$|"
                        "^[0-2]-[0-5]-0$|^0-[0-5]-[0-2]$|"
                        "^[0-2]-0-[0-5]$|^0-[0-2]-[0-5]$",
                        upg,
                    )
                    is None
                ):
                    self._error("upgrade", upg, set_upg)
                    return

            self._do_upgrades(set_upg, cpos)
        else:
            self._error("upgrade_list", set_upg)

    def target_robo(self, direction: str, clicks: int, cpos: tuple[float, float] | None = None) -> None:
        """Changes robo monkey second arm targeting.

        Unlike "target" method, this one lacks complex internal systems. Instead, it does just the following:
        -clicks on current super monkey location
        -clicks either left or right arrow to change targeting, set amount of times
        -then closes the panel

        Cannot set same targeting option for both arms.

        Args:
            direction (str): Either "left" or "right" depending which targeting direction you'd wish to click.
            clicks (int): Total amout of clicks.
            cpos (tuple[float, float] | None. Default = None): Updated current position.
        """
        PauseControl.pause_bot()

        if _maindata.maindata["internal"]["defeat_status"] or _maindata.debug_pos():
            return

        if self._name != "super":
            cprint("This monkey is not a super monkey.")
            return

        if cpos is not None:
            self._pos_x = cpos[0]
            self._pos_y = cpos[1]
        kb_mouse.click((self._pos_x, self._pos_y), shifted=True)
        if cpos is not None:
            self._update_panel_position(cpos[0])

        if self._panel_pos == "left":
            if direction == "left":
                kb_mouse.click(get_click("ingame", "target_leftpanel_leftarrow"), clicks=clicks, shifted=True)
            elif direction == "right":
                kb_mouse.click(get_click("ingame", "target_leftpanel_rightarrow"), clicks=clicks, shifted=True)
            else:
                cprint("Could not change targeting.")
        else:
            if direction == "left":
                kb_mouse.click(get_click("ingame", "target_rightpanel_leftarrow"), clicks, shifted=True)
            elif direction == "right":
                kb_mouse.click(get_click("ingame", "target_rightpanel_rightarrow"), clicks, shifted=True)
            else:
                cprint("Could not change targeting.")
        kb_mouse.press_esc()
        cprint("Changed robo monkey second arm targeting.")

    def merge(self, x: float, y: float, cpos: tuple[float, float] | None = None) -> None:
        """Merges this beast handler into another.

        Args:
            x (float): X-position of beast handler you merge into.
            y (float): Y-position of beast handler you merge into.
            cpos (tuple[float, float] | None. Default = None): Updated current position.
        """
        PauseControl.pause_bot()

        if _maindata.maindata["internal"]["defeat_status"] or _maindata.debug_pos():
            return

        if self._name != "beast":
            cprint("This monkey is not a beast handler.")
            return

        if cpos is not None:
            self._pos_x = cpos[0]
            self._pos_y = cpos[1]
        kb_mouse.click((self._pos_x, self._pos_y), shifted=True)
        if cpos is not None:
            self._update_panel_position(cpos[0])

        kb_mouse.kb_input(hotkeys["merge beast"])
        kb_mouse.click((x, y), shifted=True)
        time.sleep(0.5)
        kb_mouse.press_esc()
        time.sleep(0.1)
        cprint("Beast merged.")

    def center(self, x: float, y: float, cpos: tuple[float, float] | None = None) -> None:
        """Change monkey ace centered path location.

        Args:
            x (float): X-coordinate.
            y (float): Y-coordinate.
            cpos (tuple[float, float] | None. Default = None): Updated current position.
        """
        PauseControl.pause_bot()

        if _maindata.maindata["internal"]["defeat_status"] or _maindata.debug_pos():
            return

        if self._name != "ace":
            cprint("Can only be used on ace.")
            return

        if cpos is not None:
            self._pos_x = cpos[0]
            self._pos_y = cpos[1]
        kb_mouse.click((self._pos_x, self._pos_y), shifted=True)
        if cpos is not None:
            self._update_panel_position(cpos[0])

        kb_mouse.kb_input(hotkeys["centered path"])
        kb_mouse.click((x, y), shifted=True)
        kb_mouse.press_esc()
        cprint("Ace center location updated.")
