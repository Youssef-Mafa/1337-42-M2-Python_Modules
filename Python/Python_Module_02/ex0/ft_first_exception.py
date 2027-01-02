def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print()
    for temp in ("25", "abc"):
        print(f"Input data is '{temp}'")
        try:
            n = input_temperature(temp)
            print(f"Temperature is now {n}°C")
            print()
        except ValueError as err:
            print(f"Caught input_temperature error: {err}")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
