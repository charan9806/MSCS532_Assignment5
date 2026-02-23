# MSCS532 Assignment 5: Quicksort Algorithm

## Repo Structure

    MSCS532_Assignment5/
    ├── Results/                          # auto-generated when you run the benchmarks
    │   ├── quicksort_results.csv
    │   ├── quicksort_combined.png
    │   ├── quicksort_random.png
    │   ├── quicksort_sorted.png
    │   ├── quicksort_reverse_sorted.png
    │   ├── quicksort_repeated.png
    │   ├── quicksort_nearly_sorted.png
    │   └── quicksort_speedup.png
    ├── src/
    │   ├── quicksort_analysis.py         # deterministic + randomized quicksort, benchmarks, plots
    │   └── test_algorithms.py            # 44 unit tests
    └── README.md

## How to Run

You need Python 3.8+ and matplotlib for the plots. Run everything from the repo root.

Run the benchmarks (generates CSVs and plots in Results/):

    cd src && python quicksort_analysis.py

Run the tests:

    cd src && python -m unittest test_algorithms -v

## Quick Summary

Deterministic quicksort uses last-element pivot with Lomuto partitioning. Works well on random data (10.37 ms at n=10,000) but degrades to O(n^2) on sorted input (3,158 ms at n=10,000).

Randomized quicksort picks a random pivot before partitioning. Adds minor overhead on random data (13.06 ms) but handles sorted input at roughly the same speed (11.38 ms). A 277x improvement over deterministic on sorted arrays.

Both versions struggle on repeated elements due to Lomuto partition producing lopsided splits when most values equal the pivot. A three-way partition would fix this but was not part of the assignment scope.

44 unit tests cover both recursive and iterative versions across empty arrays, single elements, sorted, reverse-sorted, duplicate-heavy, negative, and large random inputs. All tests pass.