#!/usr/bin/env python3

import random
import typing


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    names = ["bob", "alice", "dylan", "charlie"]
    action: list[str] = [
                        "run", "eat", "sleep", "grab", "move",
                        "climb", "swim", "use", "release"]
    while True:
        player: tuple[str, str] = (random.choice(names), random.choice(action))
        yield player


def consume_event(events: list[
        tuple[str, str]]) -> typing.Generator[tuple[str, str], None, None]:
    while events:
        index = random.randrange(len(events))
        event = events[index]
        del events[index]
        yield event


def main() -> None:
    print("=== Game Data Stream Processor ===")
    i: int = 0
    event_generator: typing.Generator[
        tuple[str, str], None, None] = gen_event()
    while i < 1000:
        player = next(event_generator)
        print(f"Event {i}: Player {player[0]} did action {player[1]}")
        i += 1
    i = 0
    events: list[tuple[str, str]] = []
    while i < 10:
        events += [next(event_generator)]
        i += 1
    print(f"Built list of 10 events: {events}")
    for event in consume_event(events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events}")


if __name__ == "__main__":
    main()
