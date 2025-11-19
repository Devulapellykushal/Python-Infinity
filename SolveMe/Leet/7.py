MAX_INT = 2 ** 31 - 1  # 2,147,483,647
MIN_INT = -2 ** 31


def reverse_integer(x: int) -> int:
    """Reverse digits of a 32-bit signed integer. Return 0 on overflow."""
    sign = -1 if x < 0 else 1
    x = abs(x)
    reversed_value = 0
    while x:
        reversed_value = reversed_value * 10 + x % 10
        x //= 10
    reversed_value *= sign
    if reversed_value < MIN_INT or reversed_value > MAX_INT:
        return 0
    return reversed_value


if __name__ == "__main__":
    try:
        num = int(input())
    except ValueError:
        print("0")
    else:
        print(reverse_integer(num))
