def secure_archive(
    file_name: str,
    mode: str = "r",
    content: str = ""
) -> tuple[bool, str]:
    if mode not in ("r", "w"):
        return False, "Invalid mode"

    if "\0" in file_name:
        return False, "Error: embedded null byte"

    try:
        with open(file_name, mode) as file:
            if mode == "r":
                result = file.read()
            elif mode == "w":
                file.write(content)
                result = "Content successfully written to file"
    except (OSError, UnicodeError) as e:
        return False, str(e)
    else:
        return True, result


def main() -> None:
    print("=== Cyber Archives Security ===")

    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    result = secure_archive("ancient_fragment.txt")
    print(result)
    success, content = result

    if success:
        print(
            "\nUsing 'secure_archive' to write previous content to a new file:"
        )
        print(secure_archive("test.txt", "w", content))


if __name__ == "__main__":
    main()
