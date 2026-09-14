from .maze import Maze


class MazeSolver:

    def _has_connected(paths: list["Maze.Cell"]) -> None:
        for cell in paths:


    def solve_maze(maze: "Maze"): -> None:
        height = maze.get_height()
        width = maze.get_width()
        start = maze.get_start()
        end = maze.get_end()
        step = 0

        paths = [
            maze.get_cell(start["Y"], start["X"])
            maze.get_cell(end["Y"], end["X"])
        ]

        while (True):
            step += 1
            for cell in paths:
                cell.set_path(step)

