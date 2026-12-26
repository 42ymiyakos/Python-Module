import sys


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    print("=== Cyber Archives Recovery ===")

    try:
        print(f"Accessing file {sys.argv[1]!r}")
        file = open(sys.argv[1], "r")
        try:
            content = file.read()
        finally:
            file.close()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error opening file {sys.argv[1]!r}: {e}")
        return
    else:
        print(f"---\n\n{content}\n---")
        print(f"File {sys.argv[1]!r} closed.")


if __name__ == "__main__":
    main()
