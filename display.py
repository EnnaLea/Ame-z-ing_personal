from __future__ import annotations
import os
import subprocess
from config_parser import Config
from mazegen import (N, E, S, W, make_generator,
                     path_to_string, solve)


RESET = "\033[37m"
COLORS: list[str] = [
    "\033[37m",  # white
    "\033[32m",  # green
    "\033[34m",  # blue
    "\033[35m",  # magenta
    "\033[31m",  # red
    "\033[36m",  # cyan
]
PATH_COLOR = "\033[33m"   # giallo
ENTRY_COLOR = "\033[32m"   # verde
EXIT_COLOR = "\033[31m"   # rosso


def _clear_screen() -> None:
    """Clear the terminal (cross-platoform)
    """
    if os.name == "nt":
        subprocess.run(["cmd", "/c", "cls"], check=False)
    else:
        subprocess.run(["clear"], check=False)


def _path_cells(entry: tuple[int, int],
                path: list[int]) -> set[tuple[int, int]]:
    """Compute all cells traversed by a path.

    Args:
        entry (tuple[int, int]): starting cell coordinates.
        path (list[int]): direction bit from entry to exit.

    Returns:
        set[tuple[int, int]]: cells visited by the path, enty included.
    """
    cells: set[tuple[int, int]] = {entry}
    x, y = entry
    for d in path:
        if d == N:
            y -= 1
        elif d == S:
            y += 1
        elif d == E:
            x += 1
        elif d == W:
            x -= 1
        cells.add((x, y))
    return cells


def render(
    grid: list[list[int]],
    width: int,
    height: int,
    entry: tuple[int, int],
    exit_: tuple[int, int],
    path: list[int],
    show_path: bool,
    wall_color: str,
) -> None:
    """Render the maze as ASCII with colored walls and path.

    Args:
        grid (list[list[int]]): bitmask grid (grid[y][x]).
        width (int): maze width.
        height (int): maze height.
        entry (tuple[int, int]): entry cell.
        exit_ (tuple[int, int]): exit cell.
        path (list[int]): shortest path as direction bits.
        show_path (bool): whether to draw the path.
        wall_color (str): ANSI color code for walls.
    """
    path_cells = _path_cells(entry, path) if show_path else set()
    print(wall_color + " " + "_" * (width * 2 - 1) + RESET)

    for y in range(height):
        row = wall_color + "|" + RESET
        for x in range(width):
            cell = grid[y][x]

            # 1. Scegli contenuto e colore
            if (x, y) == entry:
                content, content_color = "E", ENTRY_COLOR
            elif (x, y) == exit_:
                content, content_color = "X", EXIT_COLOR
            elif (x, y) in path_cells:
                content, content_color = ".", PATH_COLOR
            elif cell == 15:
                content, content_color = "█", wall_color
            else:
                content, content_color = " ", ""

            # 2. Priorità: contenuto > muro sud > spazio
            if content != " ":
                south = content_color + content + RESET
            elif cell & S:
                south = wall_color + "_" + RESET
            else:
                south = " "

            row += south

            # 3. Muro est (o spazio)
            if x == width - 1:
                row += wall_color + "|" + RESET
            else:
                row += " " if not (cell & E) else wall_color + "|" + RESET
        print(row)


def run_display(
    cfg: Config,
    grid: list[list[int]],
    path: list[int],
) -> None:
    """Run the ineractive display loop.

    Commands:
        'r' regenerate the maze (new random seed),
        'p' toogle the shortest path,
        'c' cycle wall colors,
        'q' quit.

    Args:
        cfg (Config): validated configuration.
        grid (list[list[int]]): initial bitmask grid.
        path (list[int]): initial shortest path.
    """
    show_path = True
    color_idx = 0
    while True:
        _clear_screen()
        print("===A-Maze-ing===")
        print(f"Size: {cfg.width}x{cfg.height}  "
              f"Perfect: {cfg.perfect}  "
              f"Algo: {cfg.algorithm} "
              f"Path: {path_to_string(path) if path else '(none)'}")
        print()
        render(grid, cfg.width, cfg.height, cfg.entry, cfg.exit_,
               path, show_path, COLORS[color_idx])
        print()
        print("[r] Regenerate  [p] Toggle path  [c] Color [q] Quit")
        cmd = input("> ").strip().lower()
        if cmd == "q":
            break
        elif cmd == "p":
            show_path = not show_path
        elif cmd == "c":
            color_idx = (color_idx + 1) % len(COLORS)
        elif cmd == "r":
            gen = make_generator(
                algorithm=cfg.algorithm,
                width=cfg.width,
                height=cfg.height,
                seed=None,
                perfect=cfg.perfect,
                draw_42=True,
            )
            grid = gen.generate()
            assert gen.graph is not None
            path = solve(gen.graph, cfg.entry, cfg.exit_)
        else:
            print("Unknow command.")
            input("Press Enter to continue...")
