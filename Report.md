# Sorting algorithm implementations

## Insertion Sort

For the insertion sort algorithm, we went for a solution that organizes the initial array in place, essentially avoiding the creation of a new array, and allocating more memory only to store a temporary variable that holds the current key we are looking to insert.

In order to perform the sorting, we make a logical division of the initial array into a sorted and a non-sorted section. We use an index variable _**i**_ to track the position of this logical division.

We then need to maintain two nested loops. One in which this boundary variable
advances until it reaches the last element of the array, and another one that will
traverse the sorted section backwards and insert the first element of the _non-sorted_ section, known as the **key**, into the correct position of the _sorted_ section.

Initially, the sorted section corresponds to the first element of the array, which is already in a _sorted_ state. We then initialise the first loop, that starts at the second element of the array, which is the first element of the _non-sorted_ part.

On every iteration, we will start by comparing our **key** with the element immediately to its left (_**j = i - 1**_), which is the last element of the _sorted_ section of the array. If that number is greater that our **key** then we will overwrite the position of the **key** with that value. This essentially shifts the _sorted_ section one position to the right, and it is safe to overwrite the memory of our current key with its left neighbour because we start the outer loop by storing its value in a temporary variable.

After the shift, _**j**_, the index variable that we are using to track our position in the _sorted_ section, gets decreased by one, and we compare the **key** to the next element to the left in the _sorted_ section. This is repeated until the value at index _**j**_ is lower or equal than our **key**, in which case our inner loop breaks. At this point we have virtually created a slot to insert the **key**.

It is important to consider that the inner loop exits when the index _**j**_ is lower or equal to the **key**, meaning that the index to insert the current **key** is at _**j + 1**_.

Once the **key** has been inserted at the correct location, the inner loop exits and
_**i**_ gets increased, basically selecting the next element of the _non-sorted_
section as the new **key** and repeating the inner backwards scan. The inner loop
runs until **j <= 0**, basically stopping at the first element of the array.

In order to measure the number of comparisons that this algorithm performs we use
a counter variable that gets increased every time the algorithm performs a check to determine whether to shift an element or not.

Code snippet:

```python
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
        # section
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
```

> [!TODO]
>
> - [ ] Bubble Sort
> - [ ] Merge Sort
> - [ ] Quick Sort

# Theoretical analysis of the implementations

> [!TODO]
>
> - [ ] Explanation
> - [ ] Plotting the comparisons
> - [ ] Plotting the execution time
> - [ ] Discussion about the time complexity in general

# Performance in the Wine Quality dataset

We tested all our implementations for the sorting algorithms with the 111 unique alcohol values of the combined red and white wines. We recorded both the number of comparisons performed and the execution time of the whole sorting task. On the original dataset this were the results:

| Algorithm        | Execution time (seconds) | Comparisons |
| ---------------- | -----------------------: | ----------: |
| Naive_Bubble     |                 0.000802 |        6105 |
| Optimized_Bubble |                 0.000792 |        5895 |
| Insertion        |                 0.000323 |        2711 |
| Merge            |                 0.000265 |         581 |

> [!TODO]
>
> - [ ] Write small analysis

To determine how these metrics changed when the dataset was shuffled, we tested 10 independently shuffled copies of the same 111 unique values. The table reports the average execution time and comparison count across the three runs:

| Algorithm        | Average execution time (seconds) | Average comparisons |
| ---------------- | -------------------------------: | ------------------: |
| Naive_Bubble     |                         0.000858 |                6105 |
| Optimized_Bubble |                         0.000791 |                6097 |
| Insertion        |                         0.000318 |             3050.33 |
| Merge            |                         0.000211 |                 619 |

> [!TODO]
>
> - [ ] Add a nicer plot to show this
