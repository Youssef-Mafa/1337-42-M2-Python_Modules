def input_temperature(temp_str: str) -> int:
    n = int(temp_str)
    if 0 <= n <= 40:
        return n
    elif n > 40:
        raise ValueError(f"{n}°C is too hot for plants (max 40°C)")
    else:
        raise ValueError(f"{n}°C is too cold for plants (min 0°C)")


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print()
    for temp in ("25", "abc", "100", "-50"):
        print(f"Input data is '{temp}'")
        try:
            n = input_temperature(temp)
            print(f"Temperature is now {n}°C")
        except ValueError as err:
            print(f"Caught input_temperature error: {err}")
        print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
