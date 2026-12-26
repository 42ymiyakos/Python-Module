import sys


def display_content(content: str) -> None:
    print(f"---\n\n{content}\n---")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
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
        print(f"Error opening file {sys.argv[1]!r}: {e}")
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
        name = input("Enter new file name (or empty): ")
    except (EOFError, OSError, UnicodeError) as e:
        print(f"Error reading input: {e}")
        return

    if not name:
        print("Not saving data.")
        return

    if "\0" in name:
        print("Error: embedded null byte")
        return

    print(f"Saving data to {name!r}")

    try:
        file = open(name, "w")
        try:
            file.write(content)
        finally:
            file.close()
    except (OSError, UnicodeEncodeError) as e:
        print(f"Error writing file {name!r}: {e}")
        return
    else:
        print(f"Data saved in file {name!r}.")


if __name__ == "__main__":
    main()
