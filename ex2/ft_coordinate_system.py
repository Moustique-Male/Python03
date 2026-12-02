#!/usr/bin/env python3

import math


def get_player_pos() -> tuple[float, float, float]:
    raw: str = input("Enter new coordinates as floats in format 'x,y,z': ")
    try:
        parts: list[str] = raw.split(",")
        if len(parts) != 3:
            raise ValueError
    except ValueError:
        print("Invalid syntax")
        return get_player_pos()
    coordinates: list[float] = []
    try:
        for p in parts:
            coordinates += [float(p)]
    except ValueError:
        for p in parts:
            try:
                float(p)
            except ValueError as e:
                print(f"Error on parameter '{p}': {e}")
        return get_player_pos()
    return (coordinates[0], coordinates[1], coordinates[2])


def get_center_pos(f_coordinates: tuple[float, float, float],
                   s_coordinates: tuple[float, float, float]) -> float:
    return math.sqrt(
                    (s_coordinates[0] - f_coordinates[0]) ** 2
                    + (s_coordinates[1] - f_coordinates[1]) ** 2
                    + (s_coordinates[2] - f_coordinates[2]) ** 2)


def main() -> None:
    print('=== Game Coordinate System ===')
    print("\nGet a first set of coordinates")
    f_coordinates: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {f_coordinates}")
    print(f"It includes: X={f_coordinates[0]}, Y={f_coordinates[1]}, "
          f" Z={f_coordinates[2]}")
    print(f"Distance to center: "
          f"{round(get_center_pos((0.0, 0.0, 0.0), f_coordinates), 4)}")
    print("\nGet a second set of coordinates")
    s_coordinates: tuple[float, float, float] = get_player_pos()
    print(f"Distance between the 2 sets of coordinates: "
          f"{round(get_center_pos(s_coordinates, f_coordinates), 4)}")


if __name__ == '__main__':
    main()
