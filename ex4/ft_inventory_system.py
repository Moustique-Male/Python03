#!/usr/bin/env python3

import sys


def find_sep(string: str) -> int:
    pos = -1
    i = 0
    for c in string:
        if c == ":":
            pos = i
        i += 1
    return pos


def get_items() -> dict[str, int]:
    d: dict[str, int] = {}
    for arg in sys.argv[1:]:
        sep = find_sep(arg)
        if sep == -1:
            print(f"Error - invalid parameter '{arg}'")
        else:
            key = arg[:sep]
            val_str = arg[sep + 1:]
            if key in d:
                print(f"Redundant item '{key}' - discarding")
            else:
                try:
                    d[key] = int(val_str)
                except ValueError:
                    print(f"Quantity error for '{key}': "
                          f"invalid literal for int() "
                          f"with base 10: '{val_str}'")
    return d


def min_max(inventory: dict[str, int]) -> tuple[str, int, str, int]:
    keys = list(inventory.keys())
    min_key: str = keys[0]
    max_key: str = min_key
    min_val: int = inventory[min_key]
    max_val: int = min_val

    for key in keys:
        val = inventory[key]
        if val < min_val:
            min_val = val
            min_key = key
        if val > max_val:
            max_val = val
            max_key = key
    return (min_key, min_val, max_key, max_val)


def main() -> None:
    print("=== Inventory System Analysis ===")
    if len(sys.argv) < 2:
        print("The bag is empty, please... RTFM!")
        return
    inventory: dict[str, int] = get_items()
    items: list[str] = list(inventory.keys())
    quantities: list[int] = list(inventory.values())
    total: int = sum(quantities)
    print(f"Got inventory: {inventory}")
    print(f"Item list: {items}")
    print(f"Total quantity of the {len(items)} items: {total}")
    i = 0
    for item in items:
        percentage = round(quantities[i] / total * 100, 1)
        print(f"Item {item} represents {percentage}%")
        i += 1
    min_key, min_val, max_key, max_val = min_max(inventory)
    print(f"Item most abundant: {max_key}"
          f" with quantity {max_val}")
    print(f"Item least abundant: {min_key}"
          f" with quantity {min_val}")
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
