from src import MazeGenerator, MazeSolver, Config, OutputMaze, UserInterface


def show_options() -> None:
    print("Seed: " + maze_gen.get_seed() + "\n")
    print("1. generate a new maze (random seed)")
    print("2. generate a new maze (input seed)")
    print("3. regenerate maze (same seed)")
    print("4. show/unshow shortest path ", end="")
    print(f"({'on' if show_path else 'off'})")
    print("5. show/unshow maze generation animation ", end="")
    print(f"({'on' if animation else 'off'})")
    print("6. change maze color ", end="")
    print(f"(R: {themes[theme][0]}, ", end="")
    print(f"G: {themes[theme][1]}, ", end="")
    print(f"B: {themes[theme][2]})")
    print("Anything else: quit")
    print("\n\033[KWhat would you like to do?: ", end="")


def put_output(output: "OutputMaze") -> None:
    output.set_maze_hex(maze.maze_to_hex())
    output.set_entry((maze.get_start()["Y"], maze.get_start()["X"]))
    output.set_exit((maze.get_end()["Y"], maze.get_end()["X"]))
    output.set_solution(solver.get_solution())
    output.create_output()


if __name__ == "__main__":
    config = Config("config.txt", "r")
    perfect_maze = config.get_perfect()
    height = config.get_height()
    width = config.get_width()
    seed = config.get_seed()
    start = config.get_entry()
    end = config.get_exit()
    animation = config.get_animation()
    show_path = config.get_show_path()
    ani_delay = config.get_delay()
    themes = (
            (0, 150, 225),
            (239, 159, 118),
            (202, 158, 230),
            (129, 200, 190))
    theme = 0

    maze_gen = MazeGenerator(perfect_maze, height, width, seed, start, end)
    maze_gen.generate_maze(
        animation, ani_delay, show_path,
        themes[theme][0], themes[theme][1], themes[theme][2])
    maze = maze_gen.get_maze()
    solver = MazeSolver(maze_gen.get_maze())
    solver.set_maze(maze_gen.get_maze())
    solver.solve_maze(
        animation, ani_delay, show_path,
        themes[theme][0], themes[theme][1], themes[theme][2])
    if (not animation):
        UserInterface.clear_display()
        UserInterface.display(
            maze, 0, show_path,
            themes[theme][0], themes[theme][1], themes[theme][2])
    output = OutputMaze()
    while (True):
        lines = 12
        maze = maze_gen.get_maze()
        put_output(output)
        for error in config.get_errors():
            print(error)
            lines += 1
        for error in maze_gen.get_maze().get_errors():
            print(error)
            lines += 1
        show_options()
        user_input = input()
        match user_input.strip():
            case "1":
                maze_gen.random_seed()
                if (not animation):
                    UserInterface.clear_display()
                maze_gen.generate_maze(
                    animation, ani_delay, show_path,
                    themes[theme][0], themes[theme][1], themes[theme][2])
                solver.set_maze(maze_gen.get_maze())
                solver.solve_maze(
                    animation, ani_delay, show_path,
                    themes[theme][0], themes[theme][1], themes[theme][2])
                if (not animation):
                    UserInterface.display(
                        maze, 0, show_path,
                        themes[theme][0], themes[theme][1], themes[theme][2])
            case "2":
                while (True):
                    print("seed: ", end="")
                    seed = input()
                    if (len(seed) > 0):
                        break
                    print("Seed is empty, try again")
                maze_gen.set_seed(seed)
                if (not animation):
                    UserInterface.clear_display()
                maze_gen.generate_maze(
                    animation, ani_delay, show_path,
                    themes[theme][0], themes[theme][1], themes[theme][2])
                solver.set_maze(maze_gen.get_maze())
                solver.solve_maze(
                    animation, ani_delay, show_path,
                    themes[theme][0], themes[theme][1], themes[theme][2])
                if (not animation):
                    UserInterface.display(
                        maze, 0, show_path,
                        themes[theme][0], themes[theme][1], themes[theme][2])
            case "3":
                maze_gen.reset_rng()
                if (not animation):
                    UserInterface.clear_display()
                maze_gen.generate_maze(
                    animation, ani_delay, show_path,
                    themes[theme][0], themes[theme][1], themes[theme][2])
                solver.set_maze(maze_gen.get_maze())
                solver.solve_maze(
                    animation, ani_delay, show_path,
                    themes[theme][0], themes[theme][1], themes[theme][2])
                if (not animation):
                    UserInterface.display(
                        maze, 0, show_path,
                        themes[theme][0], themes[theme][1], themes[theme][2])
            case "4":
                if (show_path):
                    show_path = False
                else:
                    show_path = True
                UserInterface.clear_display()
                UserInterface.display(
                    maze, 0, show_path,
                    themes[theme][0], themes[theme][1], themes[theme][2])
            case "5":
                if (animation):
                    animation = False
                else:
                    animation = True
                print(f"\033[{lines}A")
            case "6":
                theme += 1
                if (theme >= 4):
                    theme = 0
                UserInterface.clear_display()
                UserInterface.display(
                    maze, 0, show_path,
                    themes[theme][0], themes[theme][1], themes[theme][2])
            case "":
                while (user_input.strip() == ""):
                    print("\nWhat would you like to do?: ", end="")
                    user_input = input()
            case _:
                print("Bye!")
                break
