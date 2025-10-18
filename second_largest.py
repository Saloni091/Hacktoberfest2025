def second_largest(arr):
    if len(arr) < 2:
        return -1  # Not enough elements

    first = second = -1

    for num in arr:
        if num > first:
            second = first
            first = num
        elif num != first and num > second:
            second = num

    return second if second != -1 else -1
