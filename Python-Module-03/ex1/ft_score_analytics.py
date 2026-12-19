import sys


def main() -> None:
    print("=== Player Score Analytics ===")
    scores = []
    argc = len(sys.argv)
    i = 1
    while i < argc:
        try:
            scores.append(int(sys.argv[i]))
        except ValueError:
            print(f"Invalid parameter: '{sys.argv[i]}'")
        i += 1
    if not scores:
        print(
            "No scores provided. "
            "Usage: python3 ft_score_analytics.py <score1> <score2> ..."
        )
        return
    print(f"Scores processed: {scores}")
    score_count = len(scores)
    print(f"Total players: {score_count}")
    total = sum(scores)
    print(f"Total score: {total}")
    print(f"Average score: {total / (score_count)}")
    score_max = max(scores)
    print(f"High score: {score_max}")
    score_min = min(scores)
    print(f"Low score: {score_min}")
    print(f"Score range: {score_max - score_min}")


if __name__ == "__main__":
    main()
