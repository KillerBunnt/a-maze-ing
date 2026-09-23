import os


class OutputMaze:

    def __init__(
            self, maze_hex: str = "",
            start: tuple[int, int] = (0, 0),
            end: tuple[int, int] = (0, 0),
            solution: str = ""):
        self._maze_hex = maze_hex
        self._entry = start
        self._exit = end
        self._solution = solution

    def set_maze_hex(self, maze_hex: str) -> None:
        self._maze_hex = maze_hex

    def set_entry(self, start: tuple[int, int]) -> None:
        self._entry = start

    def set_exit(self, end: tuple[int, int]) -> None:
        self._exit = end

    def set_solution(self, solution: str) -> None:
        self._solution = solution

    def create_output(self, file_name: str = "output_maze.txt") -> None:
        self._errors = []
        try:
            file = open(file_name, "w")
        except Exception:
            error = f"OutputWarning: failed to open {file}"
            error += " with write permission"
            self._errors.append(error)
            try:
                file = open(file_name, "x")
            except Exception:
                try:
                    error = f"OutputWarning: failed to create {file_name}"
                    error += ", removing and retrying"
                    self._errors.append(error)
                    os.remove(file_name)
                finally:
                    file = open(file_name, "x")

        line = f"{self._maze_hex}\n"
        line += "\n"
        line += f"{self._entry[1]},{self._entry[0]}     #entry: (x, y)\n"
        line += f"{self._exit[1]},{self._exit[0]}     #exit: (x, y)\n"
        line += "\n"
        line += f"{self._solution}     #shortest solution\n"

        file.write(line)
