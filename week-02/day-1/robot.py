# TASK 02.1.C
x = 0
y = 0
directions = ["north", "east", "south", "west"]
direction_index = 0

while True:
    command = input("robot> ").strip()
    parts = command.split()

    match parts:

        case ["quit"]:
            break

        case ["status"]:
            direction = directions[direction_index]
            print(f"at ({x}, {y}) facing {direction}")

        case ["turn", "right"]:
            direction_index = (direction_index + 1) % 4
            print(f"at ({x}, {y}) facing {directions[direction_index]}")

        case ["turn", "left"]:
            direction_index = (direction_index - 1) % 4
            print(f"at ({x}, {y}) facing {directions[direction_index]}")

        case ["move", steps]:
            if steps.isdigit():
                steps = int(steps)

                match directions[direction_index]:
                    case "north":
                        y += steps
                    case "east":
                        x += steps
                    case "south":
                        y -= steps
                    case "west":
                        x -= steps

                print(f"at ({x}, {y}) facing {directions[direction_index]}")
            else:
                print("unknown command")

        case ["teleport", new_x, new_y]:
            if new_x.lstrip("-").isdigit() and new_y.lstrip("-").isdigit():
                x = int(new_x)
                y = int(new_y)
                print(f"at ({x}, {y}) facing {directions[direction_index]}")
            else:
                print("unknown command")

        case _:
            print("unknown command")