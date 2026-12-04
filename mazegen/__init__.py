from typing import Protocol

from .constants import N, E, S, W, ALL_WALLS
from .graph import Graph
from .maze_graph import MazeGraph
from .backtracking_generator import MazeGenerator
from .kruskal_generator import KruskalMazeGenerator, DisjoinSet
from .solver import solve, path_to_string

# Pattern facade: clean and stable
# API that hides
# implementation details.
# who'll use the package doesn't need to
# know the internal
# structure of the maze code


class Generator(Protocol):
    """Common interface of all maze
        maze generator.
    """
    def generate(self) -> list[list[int]]: ...
    def to_hex_lines(self) -> list[str]: ...
    @property
    def graph(self) -> MazeGraph: ...


def make_generator(
    algorithm: str,
    width: int,
    height: int,
    seed: int | None = None,
    perfect: bool = True,
    draw_42: bool = True,
) -> Generator:
    """Return the maze generator for the
    Args:
        algorithm: Either ``"backtracking"``
        or ``"kruskal"``.
        width: Maze width.
        height: Maze height.
        seed: Optional random seed.
        perfect: Whether the maze must
        be perfect.
        draw_42: Whether to reserve cells
        for the "42" pattern.

    Returns:
        A generator exposing ``generate()``,
        ``to_hex_lines()`` and ``.graph``.

    Raises:
        ValueError: If ``algorithm`` is unknown.
    """
    if algorithm == "backtracking":
        return MazeGenerator(
            width, height,
            seed, perfect, draw_42)
    if algorithm == "kruskal":
        return KruskalMazeGenerator(
            width, height,
            seed, perfect, draw_42)
    raise ValueError(
        f"Unknown algorithm: {algorithm!r}. "
        f"Use 'backtracking' or 'kruskal'."
    )


__all__ = [
    "MazeGenerator", "KruskalMazeGenerator",
    "DisjoinSet", "Graph", "MazeGraph",
    "make_generator", "Generator",
    "solve", "path_to_string",
    "N", "E", "S", "W", "ALL_WALLS"
]

__version__ = "1.0.0"
