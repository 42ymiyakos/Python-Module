import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        raw_input = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )

        try:
            x, y, z = raw_input.split(",")
        except ValueError:
            print("Invalid syntax")
            continue

        coords: list[float] = []
        try:
            for raw in (x, y, z):
                value = float(raw)
                if value != value or value in (float("inf"), float("-inf")):
                    raise ValueError("not a finite number")
                coords.append(value)
        except ValueError as e:
            print(f"Error on parameter '{raw}': {e}")
            continue

        x_float, y_float, z_float = coords
        return x_float, y_float, z_float


def get_distance(
    first: tuple[float, float, float],
    second: tuple[float, float, float],
) -> float:
    x1, y1, z1 = first
    x2, y2, z2 = second
    return math.sqrt(
        (x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2
    )


def compare_two_positions() -> None:
    print("=== Game Coordinate System ===")

    print()
    print("Get a first set of coordinates")
    first = get_player_pos()
    print(f"Got a first tuple: {first}")
    print(f"It includes: X={first[0]}, Y={first[1]}, Z={first[2]}")
    print(f"Distance to center: {round(get_distance((0, 0, 0), first), 4)}")

    print()
    print("Get a second set of coordinates")
    second = get_player_pos()
    print(
        "Distance between the 2 sets of coordinates: "
        f"{round(get_distance(first, second), 4)}"
    )


def main() -> None:
    try:
        compare_two_positions()
    except EOFError:
        print("\nEnd of input.")
    except OverflowError:
        print("Coordinates are too large.")


if __name__ == "__main__":
    main()
