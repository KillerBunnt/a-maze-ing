from src import MazeGenerator, MazeSolver
import os

if __name__ == "__main__":
    perfect_maze = False
    height = 20
    width = 20
    seed = None
    start = (0, 0)
    end = (8, 7)
    animation = True
    show_path = True
    ani_delay = 0.01
    maze_gen = MazeGenerator(perfect_maze, height, width, seed, start, end)
    maze_gen.generate_maze(animation, ani_delay)
    solver = MazeSolver(maze_gen.get_maze())
    solver.set_maze(maze_gen.get_maze())
    solver.solve_maze(animation, ani_delay, show_path)
    while (True):
        for error in maze_gen.get_maze().get_errors():
            print(error)
        print("Seed: " + maze_gen.get_seed() + "\n")
        print("1. generate a new maze (random seed)")
        print("2. generate a new maze (input seed)")
        print("3. regenerate maze (same seed)")
        print("4. show/unshow shortest path")
        print("Anything else: quit")
        print("\nWhat would you like to do?: ", end="")
        user_input  = input()
        match user_input.strip():
            case "1":
                maze_gen.random_seed()
                maze_gen.generate_maze(animation, ani_delay, show_path)
                solver.set_maze(maze_gen.get_maze())
                solver.solve_maze(animation, ani_delay, show_path)
            case "2":
                while (True):
                    print("seed: ", end="")
                    seed = input()
                    if (len(seed) > 0):
                        break
                    print("Seed is empty, try again")
                maze_gen.set_seed(seed)
                maze_gen.generate_maze(animation, ani_delay, show_path)
                solver.set_maze(maze_gen.get_maze())
                solver.solve_maze(animation, ani_delay, show_path)
            case "3":
                maze_gen.reset_rng()
                maze_gen.generate_maze(animation, ani_delay, show_path)
                solver.set_maze(maze_gen.get_maze())
                solver.solve_maze(animation, ani_delay, show_path)
            case "4":
                if (show_path):
                    show_path = False
                else:
                    show_path = True
                maze_gen.clear_display()
                maze_gen.display(0, show_path)
            case "":
                while (user_input.strip() == ""):
                    print("\nWhat would you like to do?: ", end="")
                    user_input = input()
            case _:
                print("Bye!")
                break
