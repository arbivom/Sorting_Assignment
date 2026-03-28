# Data Structures Python Assignment 1

**Student Name:** [Omer Arbiv]

## Selected Algorithms
For this assignment, I chose to compare the following three sorting algorithms:
1. **Selection Sort (ID 2):** A simple comparison-based sorting algorithm with an $O(n^2)$ time complexity in all cases.
2. **Insertion Sort (ID 3):** An algorithm that builds the final sorted array one item at a time. It is highly efficient for small data sets or nearly sorted arrays.
3. **Merge Sort (ID 4):** A divide-and-conquer algorithm that operates in $O(n*log(n))$ time complexity.

-------------------------------------------------------------------------------------------------------

## Part B - Random Arrays Experiment

![Result 1](result1.png)

**Explanation of Results (Random Arrays):**
In this experiment, the arrays were generated with completely random integers. As the array size ($n$) increases, the performance gap between the algorithms becomes more obvious. Merge Sort ($O(n \log n)$) remains extremely fast. Selection Sort and Insertion Sort both exhibit a quadratic growth rate ($O(n^2)$). On average, Insertion Sort performs slightly better than Selection Sort on random data due to smaller constant factors, but both are fundamentally slower than Merge Sort for large inputs.

-------------------------------------------------------------------------------------------------------

## Part C - Experiment with Noise (Nearly Sorted Arrays)

![Result 2](result2.png)

**Explanation of Results (Nearly Sorted Arrays):**
In this experiment, the arrays were initially sorted, and a 5% noise level (random swapping) was made. The running times changed dramatically for **Insertion Sort** it is highly adaptive, its time complexity drops to nearly $O(n)$ when the array is almost sorted. Selection Sort, however, shows no improvement because it blindly scans the remaining unsorted portion of the array regardless of the initial order, maintaining its $O(n^2)$ runtime. Merge Sort also maintains its steady $O(n \log n)$ performance as it always divides and merges regardless of the data's initial arrangement.