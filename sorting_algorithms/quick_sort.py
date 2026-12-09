"""
Since the different pivot strategies are a little different in the way they
handle the sorting internalle, we have implemented them individually so that it is
easier to read and reason about, then created a wrapper function that takes a
string as an argument and calls the correct function, allowing us to have
a single entry point into all the implementations.
"""

import random
from typing import Literal


# First element as pivot
def quicksort_first_pivot(a_list, comparisons=0):
    # If the list has one or zero elements it is already sorted and
    # can be returned immediately along with the current comparison count
    if len(a_list) <= 1:
        return a_list, comparisons

    # Select the first element of the list as the pivot and create a new list containing the remaining elements
    pivot = a_list[0]
    remaining = a_list[1:]

    # Create two empty lists to hold elements less than and greater than the pivot
    less_than_pivot = []
    greater_than_pivot = []

    # Iterate through the remaining elements and compare each one to the pivot,
    # appending them to the appropriate list based on the comparison result,
    # and incrementing the comparison counter for each comparison made
    for x in remaining:
        comparisons += 1

        if x < pivot:
            less_than_pivot.append(x)
        else:
            greater_than_pivot.append(x)

    # Recursively sort the two lists and combine them with the pivot to produce the final sorted list
    sorted_left, comparisons = quicksort_first_pivot(less_than_pivot, comparisons)

    sorted_right, comparisons = quicksort_first_pivot(greater_than_pivot, comparisons)

    return sorted_left + [pivot] + sorted_right, comparisons


# Last element as pivot
def quicksort_last_pivot(a_list, comparisons=0):
    if len(a_list) <= 1:
        return a_list, comparisons

    # Select the last element of the list as the pivot and create a new list containing the remaining elements
    pivot = a_list[-1]
    remaining = a_list[:-1]

    # Create two empty lists to hold elements less than and greater than the pivot
    less_than_pivot = []
    greater_than_pivot = []

    # Iterate through the remaining elements and compare each one to the pivot,
    # appending them to the appropriate list based on the comparison result
    for x in remaining:
        comparisons += 1

        if x < pivot:
            less_than_pivot.append(x)
        else:
            greater_than_pivot.append(x)

    sorted_left, comparisons = quicksort_last_pivot(less_than_pivot, comparisons)

    sorted_right, comparisons = quicksort_last_pivot(greater_than_pivot, comparisons)

    # Combine the sorted left list, pivot and right list to produce the final sorted list
    #  and return it along with the comparison count
    return sorted_left + [pivot] + sorted_right, comparisons


# Random element as pivot
def quicksort_random_pivot(a_list, comparisons=0):
    if len(a_list) <= 1:
        return a_list, comparisons

    # Select a random index from the list to use as the pivot
    pivot_index = random.randint(0, len(a_list) - 1)
    pivot = a_list[pivot_index]

    # Create a new list containing the remaining elements of the original list, excluding the pivot
    remaining = a_list[:pivot_index] + a_list[pivot_index + 1 :]

    # Create two empty lists to hold elements less than and greater than the pivot
    less_than_pivot = []
    greater_than_pivot = []

    # Iterate through the remaining elements and compare each one to the pivot,
    # appending them to the appropriate list based on the comparison result
    for x in remaining:
        comparisons += 1

        if x < pivot:
            less_than_pivot.append(x)
        else:
            greater_than_pivot.append(x)

    sorted_left, comparisons = quicksort_random_pivot(less_than_pivot, comparisons)

    sorted_right, comparisons = quicksort_random_pivot(greater_than_pivot, comparisons)

    # Combine the sorted left list, pivot and right list to produce the final sorted list
    # and return it along with the comparison count
    return sorted_left + [pivot] + sorted_right, comparisons


# Median-of-three element as pivot


# Function to find the median of three values (first, middle, last)
#  and return it along with the number of comparisons made
def median_of_three(first, middle, last):
    comparisons = 0

    comparisons += 1
    if first < middle:
        comparisons += 1
        if middle < last:
            return middle, comparisons

        comparisons += 1
        if first < last:
            return last, comparisons

        return first, comparisons

    else:
        comparisons += 1
        if first < last:
            return first, comparisons

        comparisons += 1
        if middle < last:
            return last, comparisons

        return middle, comparisons


def quicksort_median_of_three(a_list, comparisons=0):
    if len(a_list) <= 1:
        return a_list, comparisons

    # With only two values, there are not three distinct candidates and the median-of-three strategy is not applicable.
    if len(a_list) == 2:
        comparisons += 1

        # Compare the two values and return them in sorted order along with the number of comparisons made
        if a_list[0] > a_list[1]:
            return [a_list[1], a_list[0]], comparisons

        return a_list, comparisons

    # State the first, middle and last elements of the list to be used as candidates
    #  for the median-of-three pivot selection strategy
    middle_index = len(a_list) // 2

    first = a_list[0]
    middle = a_list[middle_index]
    last = a_list[-1]

    # Use the median_of_three function to select the pivot and get the number of comparisons made during that process
    pivot, pivot_comparisons = median_of_three(first, middle, last)

    comparisons += pivot_comparisons

    # Create a new list containing the remaining elements of the original list, excluding the pivot
    remaining = a_list.copy()
    remaining.remove(pivot)

    # Create two empty lists to hold elements less than and greater than the pivot
    less_than_pivot = []
    greater_than_pivot = []

    # Iterate through the remaining elements and compare each one to the pivot,
    # appending them to the appropriate list based on the comparison result
    for x in remaining:
        comparisons += 1

        if x < pivot:
            less_than_pivot.append(x)
        else:
            greater_than_pivot.append(x)

    sorted_left, comparisons = quicksort_median_of_three(less_than_pivot, comparisons)

    sorted_right, comparisons = quicksort_median_of_three(
        greater_than_pivot, comparisons
    )

    # Combine the sorted left list, pivot and right list to produce the final sorted list
    # and return it along with the comparison count
    return sorted_left + [pivot] + sorted_right, comparisons


def quick_sort(
    array: list[int],
    pivot_strategy: Literal["first", "last", "random", "median"] = "median",
) -> tuple[list[int], int]:

    array = array.copy()

    strategies = {
        "first": quicksort_first_pivot,
        "last": quicksort_last_pivot,
        "random": quicksort_random_pivot,
        "median": quicksort_median_of_three,
    }

    if pivot_strategy not in ["first", "last", "random", "median"]:
        raise ValueError(f"Invalid strategy: {pivot_strategy!r}")

    function = strategies[pivot_strategy]

    array, comparisons = function(array)

    return array, comparisons
