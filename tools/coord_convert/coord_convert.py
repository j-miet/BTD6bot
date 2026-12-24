# Converts old 1920x1080 to new unbiased system.
# New system adds the +0.5 to each pixel->scalar conversion, this matches each 'x, y' float pair in a plan file,
# applies conversion then writes them back.
# How to use: write plan file name without the '.py' suffix e.g. "dark_castleEasyStandard".
# -- already updated all plan files, menu coordinates should work because they have plenty of clicking area.

import pathlib
import re
import sys

sys.path.append(str(pathlib.Path(__file__).parent.parent.parent / "btd6bot"))

from utils import plan_data

FLOAT = r"[-+]?(?:\d+\.\d*|\.\d+|\d+(?=[eE]))(?:[eE][-+]?\d+)?"
PATTERN = re.compile(rf"(?<![\w.])({FLOAT})\s*,\s*({FLOAT})(?=\s*\))")


def new_round_x(sx: float) -> float:
    return round((round(sx * 1920) + 0.5) / 1920, 13)


def new_round_y(sy: float) -> float:
    return round((round(sy * 1080) + 0.5) / 1080, 13)


def replace(match: re.Match) -> str:
    x, y = map(float, match.groups())
    return f"{new_round_x(x)!r}, {new_round_y(y)!r}"


path = pathlib.Path(__file__).parent.parent.parent / "btd6bot" / "plans"
plans = plan_data.read_plans()

for p in plans:
    plan_path = path / str(p + ".py")
    new_text, count = PATTERN.subn(replace, plan_path.read_text(encoding="utf-8"))
    path.with_name("__" + plan_path.name).write_text(new_text, encoding="utf-8")
    print(f"Replaced {count} pairs in {p}")
