import random
from random import randint
from time import perf_counter
import pandas as pd
import matplotlib.pyplot as plt


def wine_dataset_benchmark(array: list[float], shuffles: int = 5, **algorithms):
    results = []

    rand = random.Random(42)

    original_array = array.copy()

    arrays = {
        "Original": original_array,
    }

    for i in range(shuffles):
        shuffled = array.copy()
        rand.shuffle(shuffled)
        arrays[f"Shuffle_{i + 1}"] = shuffled

    for array_name, array_data in arrays.items():
        for algorithm_name, function in algorithms.items():
            start = perf_counter()
            result = function(array_data)
            sorted_array, comparisons = result[:2]
            merges = result[2] if len(result) > 2 else None
            elapsed = perf_counter() - start
            record = {
                "algorithm": algorithm_name,
                "array_type": array_name,
                "seconds": elapsed,
                "comparisons": comparisons,
                "merges": merges,
            }
            results.append(record)
    return pd.DataFrame(results)


def performance_test(input_sizes: list[int] | None = None, **algorithms):
    records = []

    array_sizes = input_sizes if input_sizes is not None else list(range(50, 1001, 50))

    for size in array_sizes:
        half = size // 2
        semi_sorted_array = [randint(1, 50) for _ in range(half)] + list(
            range(51, 51 + size - half)
        )
        random_array = [randint(0, 100) for _ in range(size)]
        ordered_array = list(range(size))
        reversed_array = ordered_array[::-1]

        arrays = {
            "Random": random_array,
            "Ordered": ordered_array,
            "Semi-sorted": semi_sorted_array,
            "Reversed": reversed_array,
        }

        for array_name, array_type in arrays.items():
            for algorithm_name, function in algorithms.items():
                start = perf_counter()
                result = function(array_type)
                sorted_array, comparisons = result[:2]
                merges = result[2] if len(result) > 2 else None
                elapsed = perf_counter() - start
                record = {
                    "algorithm": algorithm_name,
                    "array_size": size,
                    "array_type": array_name,
                    "seconds": elapsed,
                    "comparisons": comparisons,
                    "merges": merges,
                }
                records.append(record)

    return pd.DataFrame(records)


def plot_performance_results(
    results: pd.DataFrame, metric: str = "comparisons"
) -> None:

    line_styles = ["-", "--", "-.", ":", (0, (5, 1, 1, 1))]
    fig, axes = plt.subplots(2, 2, figsize=(12, 10), sharey=False)
    for ax, array_type in zip(
        axes.flat, ("Random", "Ordered", "Semi-sorted", "Reversed")
    ):
        case_data = results[results["array_type"] == array_type]

        for line_style, (algorithm, data) in enumerate(case_data.groupby("algorithm")):
            style = line_styles[line_style]
            ax.plot(data["array_size"], data[metric], label=algorithm, linestyle=style)

        ax.set_title(array_type)
        ax.set_xlabel("Input size")
        ax.set_ylabel(f"Number of {metric.title()}")
        ax.legend()
        ax.grid(True)

    fig.suptitle(f"Sorting performance: {metric}")
    fig.tight_layout()
    plt.show()
