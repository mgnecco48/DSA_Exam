def naive_bubble_sort(arr: list[int | float]) -> tuple[list[int | float], int]:
    """
    This function takes a list as an argument, makes a copy of it and
    then modifies the copy in place, leaving the original list unchanged
    and returning the sorted version of it as a new array plus the number
    of comparisons performed by the algorithm.

    The function makes the copy of the array to avoid causing side effects
    on the original data structure.
    """
    arr = arr.copy()
    n = len(arr)
    comparisons = 0

    for i in range(0, n):
        for j in range(0, n - i - 1):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                temp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = temp

    return arr, comparisons


def optimized_bubble_sort(arr: list[int | float]) -> tuple[list[int | float], int]:
    """
    This function takes a list as an argument, makes a copy of it and
    then modifies the copy in place, leaving the original list unchanged
    and returning the sorted version of it as a new array. This is to
    avoid un-expected side effect when running the function.

    This implementation stops early in the case that, on one full iteration,
    no changes have been performed. This is achieved by adding a 'swapped'
    flag. This is set to False on the beginning of every iteration, and
    changed to True every time there has been a swap. If the condition for
    the If statement is never met, the flag is not changed and thus the loop
    exists early
    """
    arr = arr.copy()
    n = len(arr)
    comparisons = 0
    for i in range(0, n):
        swapped = False
        for j in range(0, n - i - 1):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                temp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = temp
                swapped = True
        if not swapped:
            return arr, comparisons

    return arr, comparisons
