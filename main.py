from src.maze import Maze
from src.maze_generator import MazeGenerator

maze_gen = MazeGenerator(False, 30, 30)
maze_gen.generate_maze()
maze_gen.maze.render_maze()
print(maze_gen.maze.maze_to_hex())