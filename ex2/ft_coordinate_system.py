#!/usr/bin/env python3

import math

def get_player_pos() -> int:
    inputs: str = input("Enter new coordinates as floats in format 'x,y,z': ")
    x: int = 0
    y: int = 0
    z: int = 0
    try:
        for c in inputs:
            if c == ',':

    except ValueError:
        print("Invalid syntax")
        return get_player_pos()
    return x,y,z


def main() -> None:
    print('=== Game Coordinate System ===')
    coordinates: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {coordinates}")
    print(f"")
if __name__ == '__main__':
    main()