#!/usr/bin/env python3

# Lösung für ein Holzpuzzle, das mir Leon am 2026-11-26 zum Geburtstag geschenkt
# hat. Auf dem Spielbrett stehen Monate und Tage, die man mit Spielsteinen
# abdeckt, sodass nur noch das aktuelle Datum sichtbar ist.

import argparse
import datetime
import json
from collections.abc import Generator
from dataclasses import dataclass
from pathlib import Path

type Point = tuple[int, int]
type Shape = set[Point]
type Solution = dict[Point, str]


@dataclass
class Piece:
    name: str
    shape: Shape
    chiral: bool = True  # Whether mirroring changes the piece
    sym180: bool = False  # Whether piece has 180° symmetry


PIECES = [
    Piece(
        name="B",  # Block
        shape={(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)},
        chiral=False,
        sym180=True,
    ),
    Piece(
        name="L",  # Großes L
        shape={(0, 0), (1, 0), (2, 0), (0, 1), (0, 2)},
        chiral=False,
    ),
    Piece(
        name="U",  # U
        shape={(0, 0), (1, 0), (2, 0), (0, 1), (2, 1)},
        chiral=False,
    ),
    Piece(
        name="Z",  # Zickzack
        shape={(0, 0), (1, 0), (1, 1), (1, 2), (2, 2)},
        sym180=True,
    ),
    Piece(
        name="l",  # Kleines L
        shape={(0, 0), (1, 0), (2, 0), (3, 0), (0, 1)},
    ),
    Piece(
        name="t",  # Kleines T
        shape={(0, 0), (1, 0), (2, 0), (3, 0), (1, 1)},
    ),
    Piece(
        name="h",  # Kleines H
        shape={(0, 0), (1, 0), (2, 0), (2, 1), (3, 1)},
    ),
    Piece(
        name="P",  # Großes P
        shape={(0, 0), (1, 0), (2, 0), (0, 1), (1, 1)},
    ),
]

BOARD_SIZE = 7


def point_month(n: int) -> Point:
    assert 1 <= n <= 12
    n -= 1
    return (n % 6, n // 6)


def point_day(n: int) -> Point:
    assert 1 <= n <= 31
    n -= 1
    return (n % 7, 2 + n // 7)


def board_for(m: int, d: int) -> Shape:
    months = {point_month(i) for i in range(1, 13) if i != m}
    days = {point_day(i) for i in range(1, 32) if i != d}
    return months | days


def dimensions(shape: Shape) -> tuple[int, int, int, int]:
    x_min = min(s[0] for s in shape)
    x_max = max(s[0] for s in shape)
    y_min = min(s[1] for s in shape)
    y_max = max(s[1] for s in shape)
    return x_min, x_max, y_min, y_max


def mirrorings(shape: Shape, chiral: bool) -> Generator[Shape]:
    yield shape
    if chiral:
        yield {(-x, y) for x, y in shape}  # Flipped horizontally


def rotations(shape: Shape, sym180: bool) -> Generator[Shape]:
    yield shape
    yield {(-y, x) for x, y in shape}  # Rotated 90° clockwise
    if not sym180:
        yield {(-x, -y) for x, y in shape}  # Rotated 180°
        yield {(y, -x) for x, y in shape}  # Rotated 90° anticlockwise


def translated(shape: Shape, dx: int, dy: int) -> Shape:
    return {(x + dx, y + dy) for x, y in shape}


def translations(shape: Shape) -> Generator[Shape]:
    x_min, x_max, y_min, y_max = dimensions(shape)

    # y_max + dy < BOARD_SIZE
    # dy < BOARD_SIZE - y_max
    for dy in range(-y_min, BOARD_SIZE - y_max):
        for dx in range(-x_min, BOARD_SIZE - x_max):
            yield translated(shape, dx, dy)


def permutations(piece: Piece) -> Generator[Shape]:
    for m in mirrorings(piece.shape, piece.chiral):
        for r in rotations(m, piece.sym180):
            yield from translations(r)


def solve(free: Shape, remaining: list[Piece]) -> Generator[Solution]:
    if not remaining:
        yield {}
        return

    piece, *remaining = remaining

    for perm in permutations(piece):
        if len(free & perm) != len(perm):
            continue
        for solution in solve(free - perm, remaining):
            for pos in perm:
                # Solutions are never re-used, so in-place modification is fine
                solution[pos] = piece.name
            yield solution


def solutions_for(month: int, day: int) -> Generator[Solution]:
    yield from solve(board_for(month, day), PIECES)


def print_shape_on_board(shape: Shape) -> None:
    for y in range(BOARD_SIZE):
        for x in range(BOARD_SIZE):
            if (x, y) in shape:
                print("[]", end="")
            else:
                print("  ", end="")
        print()


def print_solution(solution: Solution) -> None:
    for y in range(BOARD_SIZE):
        for x in range(BOARD_SIZE):
            if (name := solution.get((x, y))) is not None:
                print(f"{name}.", end="")
            else:
                print("  ", end="")
        print()


class Args:
    month: int | None
    day: int | None


parser = argparse.ArgumentParser()
parser.add_argument("month", type=int, nargs="?")
parser.add_argument("day", type=int, nargs="?")
args = parser.parse_args(namespace=Args())

date = datetime.datetime.now().date()
month = args.month or date.month
day = args.day or date.day

dir = Path(__file__).parent
solution_file = dir / "solution.json"

for solution in solutions_for(month, day):
    data = [[solution.get((x, y)) for x in range(7)] for y in range(7)]
    solution_file.write_text(json.dumps(data))
    break
