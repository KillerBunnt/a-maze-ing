from src import MazeGenerator, MazeSolver
import os

maze_gen = MazeGenerator(False, 20, 20, None, (0, 0), (0, 0))
maze_gen.generate_maze(True, 0.01)
maze = maze_gen.get_maze()
solver = MazeSolver(maze)
solver.solve_maze()
maze_gen.display(True, 0, True)
maze_hex = maze.maze_to_hex()
# print(maze.render_maze())
print("Seed: " + maze_gen.get_seed())
# print(maze_hex)

solution = solver.get_solution()
print("Shortest Path: " + solution)

try:
    file = open("output_maze.txt", "w")
except Exception:
    try:
        file = open("output_maze.txt", "x")
    except Exception:
        try:
            os.remove("output_maze.txt")
        finally:
            file = open("output_maze.txt", "x")

start = maze.get_start()
end = maze.get_end()

line = f"{maze_hex}\n"
line += "\n"
line += f"entry: (x, y)     ({start["X"]}, {start["Y"]})\n"
line += f"exit:  (x, y)     ({end["X"]}, {end["Y"]})\n"
line += "\n"
line += f"shortest solution: {solution}\n"

file.write(line)

