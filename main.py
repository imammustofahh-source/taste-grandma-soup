"""Taste of home: one dish, one trick, one line.

Grandma's chicken soup carries the scene -- steam fogging the
windows before any technique is named, so the reader smells the
kitchen first. The trick is one concrete, doable move: char one
onion black before it meets the pot, the old habit that turns a
pale broth golden and sweet. The 90-minute simmer gives the line
its patience, and the turn at the end is pure family: the noodles
go in only after somebody has asked twice if it is ready, because
at home the soup is never served to the first asking.
"""
import os
from pathlib import Path

LINE = (
    "Grandma's chicken soup, steam fogging the windows: char one "
    "onion black, simmer the carcass 90 minutes, noodles in only "
    "after the second 'is it ready?'"
)
LIMIT = 200


def validate(text: str) -> str:
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(len(text))
    if "\n" in text:
        raise ValueError("recipe must stay on one line")
    if "chicken soup" not in text or "char one onion black" not in text:
        raise ValueError("dish or trick missing")
    if not text.endswith("'is it ready?'"):
        raise ValueError("closing turn missing")
    return text


def emit(text: str) -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(validate(text), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit(LINE)
