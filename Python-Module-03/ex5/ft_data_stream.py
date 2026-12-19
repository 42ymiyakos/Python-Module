import typing
import random


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    names = [
        "alice",
        "bob",
        "charlie",
        "dylan"
    ]
    actions = [
        "run",
        "eat",
        "sleep",
        "grab",
        "move",
        "climb",
        "swim",
        "release",
        "use"
    ]

    while True:
        name = random.choice(names)
        action = random.choice(actions)
        yield name, action


def consume_event(
    events: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:
    while events:
        index = random.randrange(len(events))
        yield events.pop(index)


def main() -> None:
    print("=== Game Data Stream Processor ===")

    events = gen_event()

    for i in range(1000):
        name, action = next(events)
        print(f"Event {i}: Player {name} did action {action}")

    pending_events: list[tuple[str, str]] = []
    for _ in range(10):
        pending_events.append(next(events))
    print(f"Built list of 10 events: {pending_events}")

    for event in consume_event(pending_events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {pending_events}")


if __name__ == "__main__":
    main()
