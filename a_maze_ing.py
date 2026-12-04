from __future__ import annotations
import sys
from config_parser import parse_config, Config
from display import run_display
from mazegen import make_generator, solve, path_to_string


def write_output(
    cfg: Config,
    lines: list[str],
    path_str: str,
) -> None:
    """Write the maze and metadata to the output file.

    Format:
        - one hex line per maze row,
        - an empty line,
        - entry coordinates,
        - exit coordinates,
        - the shortest path as a string of ``N/E/S/W``.

    Args:
        cfg: Validated configuration.
        lines: Maze rows as hexadecimal strings.
        path_str: Shortest path encoded with ``N/E/S/W``.

    Raises:
        OSError: If the file cannot be written.
    """
    with open(cfg.output_file, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
        f.write("\n")
        f.write(f"{cfg.entry[0]}, {cfg.entry[1]} \n")
        f.write(f"{cfg.exit_[0]}, {cfg.exit_[1]} \n")
        f.write(path_str + "\n")


def main() -> int:
    """Run the maze generator

    Returns:
        int: process exit code: 0 on success 1 on error
    """
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt", file=sys.stderr)
        return 1
    try:
        cfg = parse_config(sys.argv[1])
    except (OSError, ValueError) as e:
        print(f"[error] Configuration: {e}", file=sys.stderr)
        return 1

    try:
        generator = make_generator(
            algorithm=cfg.algorithm,
            width=cfg.width,
            height=cfg.height,
            seed=cfg.seed,
            perfect=cfg.perfect,
            draw_42=True,
        )
        grid = generator.generate()
        assert generator.graph is not None
        path = solve(generator.graph, cfg.entry, cfg.exit_)
    except (RuntimeError, ValueError) as e:
        print(f"[error] Generation: {e}", file=sys.stderr)
        return 1
    path_str = path_to_string(path)
    try:
        lines = generator.to_hex_lines()
        write_output(cfg, lines, path_str)
        print(f"Maze written to {cfg.output_file}"
              f"algorithm: {cfg.algorithm}")
    except OSError as e:
        print(f"[error] Output: {e}", file=sys.stderr)
        return 1
    try:
        run_display(cfg, grid, path)
    except KeyboardInterrupt:
        print("\nBye!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
