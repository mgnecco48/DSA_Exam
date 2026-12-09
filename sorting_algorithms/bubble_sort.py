def naive_bubble_sort(array: list[int | float]) -> tuple[list[int | float], int]:
    """
    This function takes a list as an argument, makes a copy of it and
    then modifies the copy in place, leaving the original list unchanged
    and returning the sorted version of it as a new array plus the number
    of comparisons performed by the algorithm.

    The function makes the copy of the array to avoid causing side effects
    on the original data structure.
    """
    array = array.copy()
    # Counter for number of comparisons, initialized to 0
    comparisons = 0
    n = len(array)

    # Iterate through the list n-1 times
    for i in range(n - 1):
        # Compares every adjacent pair of elements on each pass, which differs from the optimized version of Bubble Sort.
        for j in range(n - 1):
            # Increment the comparison counter for each comparison made
            comparisons += 1

            # Compare adjacent elements and swap them if they are in the wrong order
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]

    # The function returns the sorted list and the number of comparisons made
    return array, comparisons


def optimized_bubble_sort(array: list[int | float]) -> tuple[list[int | float], int]:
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
    array = array.copy()
    comparisons = 0
    n = len(array)

    # Iterate through the list n-1 times
    for i in range(n - 1):
        # Boolean flag to track if any swaps were made during the current pass
        swapped = False

        # The inner loop iterates through the unsorted portion of the list and does not include the last i element
        # as it is already sorted
        for j in range(n - 1 - i):
            comparisons += 1

            # Compare adjacent elements and swap them if they are in the wrong order
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
                # Set swapped to True to indicate that a swap has occurred
                swapped = True

        # No swaps means the list is already sorted and the algorithm can terminate early by breaking out of the loop
        if not swapped:
            break

    # The function returns the sorted list and the number of comparisons made
    return array, comparisons
