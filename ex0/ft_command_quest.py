#!/usr/bin/env python3

import sys


def main() -> None:
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0][2:]}")
    if len(sys.argv) < 2:
        print("No arguments provided!")
    else:
        i: int = 1
        print(f"Arguments received: {len(sys.argv) - 1}")
        while i < len(sys.argv):
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1
        print(f"Total arguments: {i}")


if __name__ == '__main__':
    main()
