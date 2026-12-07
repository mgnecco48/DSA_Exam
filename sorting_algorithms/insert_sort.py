def insert_sort(arr: list[int | float]) -> tuple[list[int | float], int]:
    """
    Implementation of insert sort. The original array is copied in the function,
    and the new array is sorted in place. This is to avoid side effects to the
    original data.

    The function also increases a counter that tracks the number of comparisons
    that the algorithm performs. This is useful to analyze the performance and
    time complexity of the algorithm across different input sizes and
    conditions.

    The function returns a tuple with the new sorted array and the comparisons
    count.
    """
    arr = arr.copy()
    n = len(arr)
    comparisons = 0

    # We start with the first element as already "sorted", so the loop starts
    # from index 1 on a zero based language like python
    for i in range(1, n):
        # The key, or current element is the one to the right of the ordered
        # section, so i as the loop progresses
        key = arr[i]
        # We start scanning backwards from the last element of the ordered section
        j = i - 1
        # We scan backwards, stopping at j = 0, so the first element of the array
        while j >= 0:
            comparisons += 1
            # Here we check if the current element in the ordered section is
            # greater than the key we chose at the beginning of the loop
            if arr[j] > key:
                # We dont swap yet, we just "move" that element to the right
                arr[j + 1] = arr[j]
                # decreasing j to keep scanning backwards
                j -= 1
            else:
                # if the key is greater than the current element in the ordered
                # portion of the array, it means there are no more shifts
                # needed, and we can exit the inner loop.
                break

        # Here we 'insert' the key element at the "space" we made.
        arr[j + 1] = key

    return arr, comparisons
