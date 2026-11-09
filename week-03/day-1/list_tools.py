def find_max(nums: list[float]) -> float | None:
    """
    Return the largest number in the list.
    Return None if the list is empty.
    """
    if not nums:
        return None

    largest = nums[0]

    for num in nums:
        if num > largest:
            largest = num

    return largest


def second_largest(nums: list[int]) -> int | None:
    """
    Return the second largest distinct number.
    Return None if there is no second distinct number.
    """
    largest = None
    second = None

    for num in nums:
        if largest is None or num > largest:
            second = largest
            largest = num

        elif num != largest and (second is None or num > second):
            second = num

    return second


def reverse_copy(items: list) -> list:
    """
    Return a new list with elements in reverse order.
    The original list remains unchanged.
    """
    result = []

    for i in range(len(items) - 1, -1, -1):
        result.append(items[i])

    return result


def remove_all(items: list, target) -> list:
    """
    Return a new list without any occurrence of target.
    The original list remains unchanged.
    """
    result = []

    for item in items:
        if item != target:
            result.append(item)

    return result


def chunk(items: list, size: int) -> list[list]:
    """
    Split the list into smaller lists of the given size.
    The last chunk may contain fewer elements.
    """
    if size <= 0:
        raise ValueError("Size must be greater than zero.")

    result = []

    for i in range(0, len(items), size):
        result.append(items[i:i + size])

    return result


def rotate(items: list, k: int) -> list:
    """
    Rotate the list to the right by k positions.
    Supports negative k and values greater than list length.
    The original list remains unchanged.
    """
    if not items:
        return []

    k = k % len(items)

    return items[-k:] + items[:-k] if k != 0 else items.copy()