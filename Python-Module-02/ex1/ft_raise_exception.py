def input_temperature(temp_str: str) -> int:
    temperature = int(temp_str)
    if temperature > 40:
        raise ValueError(f"{temperature}°C is too hot for plants (max 40°C)")
    elif temperature < 0:
        raise ValueError(f"{temperature}°C is too cold for plants (min 0°C)")
    return temperature


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===")
    print()
    for temp_str in ("25", "abc", "100", "-50"):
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
