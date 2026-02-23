import time
import random
import copy
import sys
import csv
import os

sys.setrecursionlimit(50000)


# deterministic quicksort — always picks the last element as pivot

def quicksort_deterministic(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low < high:
        p = partition_deterministic(arr, low, high)
        quicksort_deterministic(arr, low, p - 1)
        quicksort_deterministic(arr, p + 1, high)

def partition_deterministic(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


# randomized quicksort — picks a random pivot then does lomuto partition

def quicksort_randomized(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low < high:
        p = partition_randomized(arr, low, high)
        quicksort_randomized(arr, low, p - 1)
        quicksort_randomized(arr, p + 1, high)

def partition_randomized(arr, low, high):
    pivot_idx = random.randint(low, high)
    arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]
    return partition_deterministic(arr, low, high)


# iterative versions for large inputs that would blow the call stack

def quicksort_deterministic_iter(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    stack = [(low, high)]
    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue
        pivot = arr[hi]
        i = lo - 1
        for j in range(lo, hi):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[hi] = arr[hi], arr[i + 1]
        p = i + 1
        stack.append((lo, p - 1))
        stack.append((p + 1, hi))

def quicksort_randomized_iter(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    stack = [(low, high)]
    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue
        pivot_idx = random.randint(lo, hi)
        arr[pivot_idx], arr[hi] = arr[hi], arr[pivot_idx]
        pivot = arr[hi]
        i = lo - 1
        for j in range(lo, hi):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[hi] = arr[hi], arr[i + 1]
        p = i + 1
        stack.append((lo, p - 1))
        stack.append((p + 1, hi))


# benchmarking

def generate_input(dist, n):
    if dist == "Random":
        return [random.randint(0, n * 10) for _ in range(n)]
    elif dist == "Sorted":
        return list(range(n))
    elif dist == "Reverse-Sorted":
        return list(range(n, 0, -1))
    elif dist == "Repeated":
        return [random.randint(1, 5) for _ in range(n)]
    elif dist == "Nearly-Sorted":
        arr = list(range(n))
        swaps = max(1, n // 20)
        for _ in range(swaps):
            a, b = random.randint(0, n - 1), random.randint(0, n - 1)
            arr[a], arr[b] = arr[b], arr[a]
        return arr
    return []

def time_sort(sort_fn, arr):
    start = time.perf_counter()
    sort_fn(arr)
    end = time.perf_counter()
    return (end - start) * 1000

def run_benchmarks():
    sizes = [100, 500, 1000, 5000, 10000]
    distributions = ["Random", "Sorted", "Reverse-Sorted", "Repeated", "Nearly-Sorted"]
    trials = 3
    results = []

    for dist in distributions:
        for n in sizes:
            det_times, rand_times = [], []
            for _ in range(trials):
                base = generate_input(dist, n)

                # use iterative versions for sorted/reverse on large n
                # because deterministic with last-element pivot hits O(n^2) recursion depth
                use_iter = dist in ("Sorted", "Reverse-Sorted") and n > 1000

                arr1 = copy.deepcopy(base)
                if use_iter:
                    det_times.append(time_sort(quicksort_deterministic_iter, arr1))
                else:
                    det_times.append(time_sort(quicksort_deterministic, arr1))

                arr2 = copy.deepcopy(base)
                if use_iter:
                    rand_times.append(time_sort(quicksort_randomized_iter, arr2))
                else:
                    rand_times.append(time_sort(quicksort_randomized, arr2))

            row = {
                "distribution": dist,
                "size": n,
                "Deterministic": round(sum(det_times) / trials, 4),
                "Randomized": round(sum(rand_times) / trials, 4),
            }
            results.append(row)
            print(f"{dist}, n={n}: Det={row['Deterministic']:.4f}ms  Rand={row['Randomized']:.4f}ms")

    return results

def save_csv(results, filepath):
    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["distribution", "size", "Deterministic", "Randomized"])
        writer.writeheader()
        writer.writerows(results)

def make_plots(results, out_dir):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed, skipping plots")
        return

    distributions = ["Random", "Sorted", "Reverse-Sorted", "Repeated", "Nearly-Sorted"]

    # combined plot
    fig, axes = plt.subplots(2, 3, figsize=(16, 10))
    fig.suptitle("Quicksort: Deterministic vs Randomized", fontsize=14, fontweight="bold")
    axes_flat = axes.flatten()
    for idx, dist in enumerate(distributions):
        ax = axes_flat[idx]
        subset = [r for r in results if r["distribution"] == dist]
        sizes = [r["size"] for r in subset]
        ax.plot(sizes, [r["Deterministic"] for r in subset], "r-o", label="Deterministic")
        ax.plot(sizes, [r["Randomized"] for r in subset], "b-s", label="Randomized")
        ax.set_title(dist)
        ax.set_xlabel("n")
        ax.set_ylabel("Time (ms)")
        ax.legend()
        ax.grid(True, alpha=0.3)
    axes_flat[5].set_visible(False)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "quicksort_combined.png"), dpi=150, bbox_inches="tight")
    plt.close()

    # individual plots per distribution
    for dist in distributions:
        subset = [r for r in results if r["distribution"] == dist]
        sizes = [r["size"] for r in subset]
        plt.figure(figsize=(8, 5))
        plt.plot(sizes, [r["Deterministic"] for r in subset], "r-o", label="Deterministic")
        plt.plot(sizes, [r["Randomized"] for r in subset], "b-s", label="Randomized")
        plt.title(f"Quicksort \u2014 {dist} Input")
        plt.xlabel("Array Size (n)")
        plt.ylabel("Average Time (ms)")
        plt.legend()
        plt.grid(True, alpha=0.3)
        fname = f"quicksort_{dist.lower().replace('-', '_')}.png"
        plt.savefig(os.path.join(out_dir, fname), dpi=150, bbox_inches="tight")
        plt.close()

    # speedup ratio plot
    plt.figure(figsize=(10, 6))
    for dist in distributions:
        subset = [r for r in results if r["distribution"] == dist]
        sizes = [r["size"] for r in subset]
        ratios = []
        for r in subset:
            if r["Randomized"] > 0:
                ratios.append(r["Deterministic"] / r["Randomized"])
            else:
                ratios.append(1.0)
        plt.plot(sizes, ratios, "-o", label=dist)
    plt.axhline(y=1.0, color="black", linestyle="--", alpha=0.5, label="Equal performance")
    plt.title("Speedup Ratio: Deterministic / Randomized")
    plt.xlabel("Array Size (n)")
    plt.ylabel("Ratio (>1 means randomized is faster)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig(os.path.join(out_dir, "quicksort_speedup.png"), dpi=150, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Results")
    os.makedirs(out_dir, exist_ok=True)

    print("Running quicksort benchmarks...")
    results = run_benchmarks()
    save_csv(results, os.path.join(out_dir, "quicksort_results.csv"))
    make_plots(results, out_dir)
    print(f"\nResults saved to {out_dir}/")