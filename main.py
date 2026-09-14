from src.maze_generator import MazeGenerator
from src.maze_solver import MazeSolver

maze_gen = MazeGenerator(False, 20, 20)
maze_gen.generate_maze()
solver = MazeSolver(maze_gen.get_maze())
solver.solve_maze()
maze_gen.maze.render_maze()
print(maze_gen.maze.maze_to_hex())
