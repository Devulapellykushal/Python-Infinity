from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    """Return indices of the first pair of numbers that adds up to target."""
    seen = {}
    for idx, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return [seen[complement], idx]
        seen[value] = idx
    return []


if __name__ == "__main__":
    numbers = [2, 7, 11, 15]
    total = 9
    print(two_sum(numbers, total))

