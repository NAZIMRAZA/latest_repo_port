"""
Day 1 - Two Sum (hash map)

Problem:
    Given a list of numbers and a target, return the indices of the
    two numbers that add up to the target.

Idea:
    Walk through the list once. For each number x, we need
    (target - x). If that partner was already seen, we are done.
    A dictionary (hash map) remembers value -> index, so each
    lookup is O(1) instead of scanning the whole list again.

Time:  O(n)   - one pass
Space: O(n)   - dictionary stores up to n entries
"""


def two_sum(nums, target):
    seen = {}  # value -> index
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], i]
        seen[x] = i
    return []


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([1, 2, 3], 100) == []
    print("All tests passed:", two_sum([2, 7, 11, 15], 9))
