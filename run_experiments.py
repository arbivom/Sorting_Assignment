import argparse
import random
import time
import numpy as np
import matplotlib.pyplot as plt
import sys

# Increase recursion depth so Quick Sort / Merge Sort won't crash on very large arrays
sys.setrecursionlimit(2000000)

# ==========================================
# Part A: Sorting Algorithms Implementation
# ==========================================

# Bubble Sort: Repeatedly steps through the list, compares adjacent elements 
# and swaps them if they are in the wrong order.
# Time Complexity: O(n^2) worst/average case.
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        # The last i elements are already in place, so we don't need to check them again
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        # If no two elements were swapped by inner loop, then the array is sorted
        if not swapped:
            break

# Selection Sort: Sorts an array by repeatedly finding the minimum element 
# from the unsorted part and putting it at the beginning.
# Time Complexity: O(n^2) in all cases (even if already sorted).
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        # Find the minimum element in remaining unsorted array
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        # Swap the found minimum element with the first element
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

# Insertion Sort: Builds the sorted array one element at a time.
# Time Complexity: O(n^2) worst case, O(n) best case (nearly sorted).
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # Move elements of arr[0..i-1], that are greater than key, 
        # to one position ahead of their current position
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

# Merge Sort: divides the array in half, calls itself for the two halves, and then merges the two sorted halves.
# Time Complexity: O(n*log(n)) in all cases.
def merge_sort(arr):
    # Base condition: if the array has 1 or 0 elements, it is already sorted
    if len(arr) > 1:
        # Find the middle point to divide the array into two halves
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]
        # Recursively sort the first and second halves
        merge_sort(L)
        merge_sort(R)
        i = j = k = 0
        # Merge the temp arrays back into the original arr
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1
            
        # Checking if any element was left in Left array (L)
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
            
        # Checking if any element was left in Right array (R)
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1

# Quick Sort: picks a pivot element and partitions the array around it.
# Time Complexity: O(n log n) average, O(n^2) worst case.
def quick_sort(arr):
    # Base condition
    if len(arr) <= 1:
        return arr
    # Pick the middle element as the pivot
    pivot = arr[len(arr) // 2]
    
    # Create 3 new lists: elements smaller, equal, and larger than the pivot
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    # Rearrange the original array to simulate in-place sorting
    res = quick_sort(left) + middle + quick_sort(right)
    for i in range(len(arr)):
        arr[i] = res[i]

# mapping user-input to their corresponding sorting functions This makes it easy to choose an algorithm in the terminal
ALGORITHMS = {
    1: ("Bubble Sort", bubble_sort),
    2: ("Selection Sort", selection_sort),
    3: ("Insertion Sort", insertion_sort),
    4: ("Merge Sort", merge_sort),
    5: ("Quick Sort", quick_sort)
}

# ==========================================
# Parts B & C: Array Generation and Experiments
# ==========================================

def generate_array(size, exp_type):
    if exp_type == 0:
        # Completely random array (Part B)
        # Generates 'size' amount of random integers between 1 and 10000
        return [random.randint(1, 10000) for _ in range(size)]
    else:
        # Nearly sorted array with noise (Part C)
        # First, create a perfectly sorted list: [1, 2, 3, ..., size]
        arr = list(range(1, size + 1))
        
        # Determine the noise level based on the experiment type (1 or 2)
        noise_level = 0.05 if exp_type == 1 else 0.20
        
        # Calculate how many swaps are needed to reach the desired noise level
        # Divide by 2 because each swap involves 2 elements
        num_swaps = int(size * noise_level / 2) 
        
        # Perform random swaps to introduce the "noise"
        for _ in range(num_swaps):
            idx1, idx2 = random.randint(0, size - 1), random.randint(0, size - 1)
            arr[idx1], arr[idx2] = arr[idx2], arr[idx1]
        return arr

def main():
    # Command Line Interface setup (Part D)
    # This allows us to pass arguments like '-a 2 3' directly from the terminal
    parser = argparse.ArgumentParser()
    # nargs='+' means it accepts a list of values (one or more)
    parser.add_argument('-a', type=int, nargs='+', required=True, help="Algorithm IDs")
    parser.add_argument('-s', type=int, nargs='+', required=True, help="Array sizes")
    parser.add_argument('-e', type=int, required=True, help="Experiment type: 0=Random, 1=5% noise, 2=20% noise")
    parser.add_argument('-r', type=int, required=True, help="Number of repetitions")
    
    # Parse the arguments typed by the user
    args = parser.parse_args()

    # Prepare data structure to store results
    # Creates a dictionary like: {2: {'mean': [], 'std': []}, 3: {'mean': [], 'std': []}}
    results = {algo_id: {'mean': [], 'std': []} for algo_id in args.a}

    # Run experiments
    # Loop 1: Go through each requested array size (e.g., 100, 500, 1000)
    for size in args.s:
        print(f"\n Testing array size: {size}")
        
        # Loop 2: Go through each requested algorithm ID (e.g., 2, 3, 4)
        for algo_id in args.a:
            name, func = ALGORITHMS[algo_id]
            times = []
            
            # Loop 3: Repeat the sorting 'r' times to get a reliable average
            for _ in range(args.r):
                arr = generate_array(size, args.e)
                
                # Start the stopwatch
                start_time = time.time()
                # Run the selected sorting function
                func(arr)
                # Stop the stopwatch
                end_time = time.time()
                
                # Record the time it took
                times.append(end_time - start_time)
            
            # Calculate mean (average) and standard deviation using numpy
            mean_time = np.mean(times)
            std_time = np.std(times)
            
            # Save the calculated stats into our results dictionary
            results[algo_id]['mean'].append(mean_time)
            results[algo_id]['std'].append(std_time)
            
            # Print the result for this specific algorithm and size
            print(f"   {name}: {mean_time:.4f}s ± {std_time:.4f}s")

    # ==========================================
    # Plotting and Saving Graphs
    # ==========================================
    # Create a new figure
    plt.figure(figsize=(10, 6))
    
    # Loop through the algorithms to draw their lines on the graph
    for algo_id in args.a:
        name, _ = ALGORITHMS[algo_id]
        means = np.array(results[algo_id]['mean'])
        stds = np.array(results[algo_id]['std'])
        
        # Plot the main line (mean runtime vs array size)
        plt.plot(args.s, means, label=name, marker='o')
        # Plot the shaded area representing standard deviation (error margins)
        plt.fill_between(args.s, means - stds, means + stds, alpha=0.2)

    # Add labels to the X and Y axes
    plt.xlabel('Array size (n)')
    plt.ylabel('Runtime (seconds)')
    
    # Determine the title and filename based on the experiment type (-e)
    if args.e == 0:
        title = 'Runtime Comparison (Random Arrays)'
        filename = 'result1.png'
    elif args.e == 1:
        title = 'Runtime Comparison (Nearly Sorted, noise=5%)'
        filename = 'result2.png'
    else:
        title = 'Runtime Comparison (Nearly Sorted, noise=20%)'
        filename = 'result2.png'
        
    # Apply the title, and draw a grid
    plt.title(title)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    
    # Save the generated plot as an image file in the current folder
    plt.savefig(filename)

if __name__ == '__main__':
    main()