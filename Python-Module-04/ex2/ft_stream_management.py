import sys


def display_content(content: str) -> None:
    print(f"---\n\n{content}\n---")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return

    print("=== Cyber Archives Recovery & Preservation ===")

    try:
        print(f"Accessing file {sys.argv[1]!r}")
        file = open(sys.argv[1], "r")
        try:
            content = file.read()
        finally:
            file.close()
    except (OSError, UnicodeDecodeError) as e:
        sys.stderr.write(f"[STDERR] Error opening file {sys.argv[1]!r}: {e}\n")
        return
    else:
        display_content(content)
        print(f"File {sys.argv[1]!r} closed.")

    content = content.replace("\n", "#\n")
    if content and not content.endswith("\n"):
        content += "#"

    print("\nTransform data:")
    display_content(content)

    try:
        sys.stdout.write("Enter new file name (or empty): ")
        sys.stdout.flush()
        name = sys.stdin.readline().removesuffix("\n")
    except (OSError, UnicodeError) as e:
        sys.stderr.write(f"[STDERR] Error reading input: {e}\n")
        return

    if not name:
        print("Not saving data.")
        return

    if "\0" in name:
        sys.stderr.write("[STDERR] Error: embedded null byte\n")
        return

    print(f"Saving data to {name!r}")

    try:
        file = open(name, "w")
        try:
            file.write(content)
        finally:
            file.close()
    except (OSError, UnicodeEncodeError) as e:
        sys.stderr.write(f"[STDERR] Error opening file {name!r}: {e}\n")
        print("Data not saved.")
        return
    else:
        print(f"Data saved in file {name!r}.")


if __name__ == "__main__":
    main()
