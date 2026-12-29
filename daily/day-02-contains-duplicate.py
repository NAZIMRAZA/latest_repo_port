"""
Day 2 - Contains Duplicate (hash set)

Problem:
    Given a list of numbers, return True if any number appears
    at least twice, otherwise return False.

Idea:
    Walk through the list once and keep every number we have
    already seen in a set. Before adding a number, check if it
    is already in the set. If yes, it is a duplicate. A set
    lookup is O(1) on average, so we never scan the list again.
    This is the same "remember what you saw" trick as Day 1,
    but a set stores only values, not value -> index.

Time:  O(n)   - one pass
Space: O(n)   - set stores up to n numbers
"""


def contains_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False


if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
    assert contains_duplicate([]) is False
    assert contains_duplicate([7]) is False
    assert contains_duplicate([5, 5]) is True
    print("All tests passed:", contains_duplicate([1, 2, 3, 1]))
