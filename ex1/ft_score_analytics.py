#!/usr/bin/env python3

import sys


def test_scores(scores: list[str]) -> list[int]:
    valid_scores: list[int] = []
    for s in scores:
        try:
            valid_scores = valid_scores + [int(s)]
        except ValueError:
            print(f"Invalid score: {s}")
    return valid_scores


def main() -> None:
    print("=== Player Score Analytics ===")
    scores: list[int] = test_scores(sys.argv[1:])
    if len(sys.argv) > 1 and len(scores) == len(sys.argv) - 1:
        print(f"Score processed: {scores}")
        print(f"Total players: {len(scores)}")
        print(f"Total score: {sum(scores)}")
        print(f"Average score: {sum(scores) / len(scores)}")
        print(f"High score: {max(scores)}")
        print(f"Low score: {min(scores)}")
        print(f"Score range: {max(scores) - min(scores)}")
    else:
        print("No scores provided. Usage: "
              "python3 ft_score_analytics.py <score1> <score2> ...")


if __name__ == '__main__':
    main()
