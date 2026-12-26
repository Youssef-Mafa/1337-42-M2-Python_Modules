def helper_count(days, n):
    if n > days:
        return
    print(f"Day {n}")
    helper_count(days, n + 1)


def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    helper_count(days, 1)
    print("Harvest time!")
