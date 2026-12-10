def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print()
    for temp_str in ("25", "abc"):
        print(f"Input data is '{temp_str}'")
        try:
            temperature = input_temperature(temp_str)
        except ValueError as e:
            print(f"Caught input_temperature error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
        else:
            print(f"Temperature is now {temperature}°C")
        print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
