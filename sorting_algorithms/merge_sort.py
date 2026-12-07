def merge_pair(left_array: list[int], right_array: list[int]) -> tuple[list[int], int]:
    # TODO: Write Docstring
    merged = []
    comparisons = 0
    i = 0
    j = 0

    while i < len(left_array) and j < len(right_array):
        comparisons += 1
        if left_array[i] <= right_array[j]:
            merged.append(left_array[i])
            i += 1
        else:
            merged.append(right_array[j])
            j += 1

    merged.extend(left_array[i:])
    merged.extend(right_array[j:])
    return merged, comparisons


def print_steps(array, section_size):
    # TODO: Docstring and annotations
    n = len(array)
    for i in range(0, n, section_size * 2):
        start = i
        mid = min(start + section_size, n)
        end = min(start + section_size * 2, n)

        left = " ".join(map(str, array[start:mid]))
        right = " ".join(map(str, array[mid:end])) or "---"

        print(f"[{left}] <-> [{right}]", end=" | ")
    print()


def merge_sort(array: list[int], DEBUG=False) -> tuple[list[int], int]:
    # TODO: Doscting and annotations
    array = array.copy()

    n = len(array)
    comparisons = 0

    section_size = 1
    while section_size < n:
        if DEBUG == True:
            print_steps(array, section_size)
        for i in range(0, n, section_size * 2):
            start = i
            mid = min(start + section_size, n)
            end = min(start + section_size * 2, n)

            left = array[start:mid]
            right = array[mid:end]

            # skipping the merge if there is no pair array
            if not right:
                continue
            # Checking if the pairs are already ordered
            elif left[-1] <= right[0]:
                comparisons += 1
                continue
            # Running the merge loop only of necessary
            else:
                array[start:end], local_comparisons = merge_pair(left, right)
                comparisons += local_comparisons

        section_size *= 2

    return array, comparisons
