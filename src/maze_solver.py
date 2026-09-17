from .maze import Maze


class MazeSolver:
    """Solves a maze and generates the path from start to end."""

    def __init__(self, maze: Maze) -> None:
        self._maze = maze

    def _connected_cells(
                        self, maze: "Maze",
                        paths: list[tuple[str, "Maze.Cell"]],
                        prev: list[tuple[str, "Maze.Cell"]]
                        ) -> list["Maze.Cell"]:
        """Find the cells where the start and end paths connect."""
        for cell in paths:
            neighbours = maze.get_cell_neighbours(
                cell[1].get_y(),
                cell[1].get_x())

            if (cell[0] == "S"):
                opposite = "E"
            else:
                opposite = "S"
            if ((opposite, cell[1]) in paths):
                ret = [cell[1]]
                s_path = False
                e_path = False
                for neighbour in neighbours:
                    if (cell[1].get_wall(neighbour)):
                        continue
                    if (not s_path):
                        if (("S", neighbours[neighbour]) in prev):
                            ret.append(neighbours[neighbour])
                            s_path = True
                    if (not e_path):
                        if (("E", neighbours[neighbour]) in prev):
                            ret.append(neighbours[neighbour])
                            e_path = True

                return (ret)
            for neighbour in neighbours:
                if (
                    not cell[1].get_wall(neighbour) and
                    neighbours[neighbour] is not None and
                    neighbours[neighbour].get_path() == cell[1].get_path() and
                    (opposite, neighbours[neighbour]) in paths
                ):
                    return ([cell[1], neighbours[neighbour]])
        return ([])

    def solve_maze(self) -> None:
        """Find the solution by expanding paths from start and end."""
        maze: "Maze" = self._maze
        start: dict[str, int] = maze.get_start()
        end: dict[str, int] = maze.get_end()
        step = 0

        paths = [
            ("S", maze.get_cell(start["Y"], start["X"])),
            ("E", maze.get_cell(end["Y"], end["X"]))
        ]
        prev: list[tuple[str, "Maze.Cell"]] = []
        connected: list["Maze.Cell"] = []
        while (len(paths) > 0):
            step += 1

            for cell in paths:
                cell[1].set_path(step)

            next_steps: list[tuple[str, "Maze.Cell"]] = []

            connected = self._connected_cells(maze, paths, prev)
            if (not len(connected) == 0):
                break

            for cell in paths:
                neighbours = maze.get_cell_neighbours(
                                                    cell[1].get_y(),
                                                    cell[1].get_x())
                for neighbour in neighbours:
                    if (
                        neighbours[neighbour] is not None and
                        not cell[1].get_wall(neighbour) and
                        neighbours[neighbour].get_path() == 0 and
                        (cell[0], neighbours[neighbour]) not in next_steps
                    ):
                        next_steps.append((cell[0], neighbours[neighbour]))
            prev = paths
            paths = next_steps

        if (len(connected) == 3):
            connected[0].confirm_path()
            connected.pop(0)
        while (step > 0):
            back_set = []
            for path in connected:
                neighbours = maze.get_cell_neighbours(
                                                    path.get_y(),
                                                    path.get_x())
                for neighbour in neighbours:
                    if (
                        neighbours[neighbour] is not None and
                        not path.get_wall(neighbour) and
                        neighbours[neighbour].get_path() > 0 and
                        neighbours[neighbour].get_path() < step
                    ):
                        back_set.append(neighbours[neighbour])
                        break
                path.confirm_path()
            connected = back_set
            step -= 1

    def get_solution(self) -> str:
        """Return the directions needed to travel from start to end."""
        maze = self._maze
        if (maze.get_cell(0, 0).get_path() == 0):
            self.solve_maze()

        sol = ""
        start = maze.get_start()
        end = maze.get_end()
        end_cell = maze.get_cell(end["Y"], end["X"])
        cell = maze.get_cell(start["Y"], start["X"])
        direction = ""

        while (cell != end_cell):
            neighbours = maze.get_cell_neighbours(cell.get_y(), cell.get_x())
            if (direction == "N"):
                neighbours.pop("S")
            elif (direction == "S"):
                neighbours.pop("N")
            elif (direction == "E"):
                neighbours.pop("W")
            elif (direction == "W"):
                neighbours.pop("E")
            for neighbour in neighbours:
                if (not cell.get_wall(neighbour) and neighbours[neighbour].get_path() == -1):
                    cell = neighbours[neighbour]
                    sol += neighbour
                    direction = neighbour
                    break
            if (direction == ""):
                break
        return (sol)
