import time
import random
import gc

def counting_sort_by_digit(arr, exp, output_buffer):
    """
    sort elements based on significant digit represented by 'exp' (1s, 10s, 100s, etc.)
    """
    n = len(arr) #get total number of items to sort
    count = [0] * 10 #base 10 buckets [0-9]

    #1 Frequency Count
    for i in range(n):
        #extract digit at the current 'exp' place
        index = (arr[i] // exp) % 10
        count[index] += 1 #increment the counter for digit

    #2 change count[i] so it contains the actual position in output[]
    # if count[0] is 5, numbers ending in '0' will take up indices 0-4
    #count[1] will start at index 5
    for i in range(1, 10):
        count[i] += count[i - 1]
    
    #3 build the output array
    #traverse in reverse (n-1 down to 0) to maintain stability
    #stability ensures that numbers with the same digit keep their relative order
    i = n - 1
    while i >= 0:
        index = (arr[i] // exp) % 10
        output_buffer[count[index] - 1] = arr[i]
        count[index] -= 1
        i -= 1
    
    #4 copy the sorted data from the temp buffer back into the main array
    for i in range(n):
        arr[i] = output_buffer[i]

def radix_sort(arr):
    """
    Driver function for Radix Sort. Handles Negatives and Positives separately.
    """
    if not arr: return arr
    
    # Standard radix will fail on negative numbers
    #split list into two parts to process separately
    negatives = [x for x in arr if x < 0]
    positives = [x for x in arr if x >= 0]

    # Helper to sort a subset
    def sort_subset(subset):
        if not subset: return
        #instead of creating a new list inside counting_sort every time, we create
        #one buffer here and pass it down. 
        buffer = [0] * len(subset) # Allocation optimisation
        max_val = max(subset) #find biggest number to know when to stop
        exp = 1 #start at the 1s place (10^0)
        #loop until exp is larger than the largest number
        while max_val // exp > 0:
            counting_sort_by_digit(subset, exp, buffer) #sort by current digit
            exp *= 10 #move to next digit (1->10->100)
            
    # Sort Positives
    sort_subset(positives) 
    
    # Sort Negatives (process as absolute, then reverse)
    if negatives:
        #convert negatives to absolute values (positive) so radix work
        negatives = [abs(x) for x in negatives]
        sort_subset(negatives) #sort them (eg, -1 becomes 1, -10 becomes 10)
        negatives = [-x for x in reversed(negatives)] #reverse the list

    arr[:] = negatives + positives #put sorted negative then sorted positive

"""
testing
"""
def run_benchmark():
    sizes = [50_000, 100_000, 200_000, 400_000] #sizes
    print(f"{'N':<10} | {'Radix (s)':<10} | {'Ratio':<6} | {'Standard (s)':<12} | {'Ratio':<6}")
    print("-" * 65)

    prev_radix = 0
    prev_std = 0

    for N in sizes:
        data = [random.randint(-10_000_000, 10_000_000) for _ in range(N)]
        data_copy = data.copy()

        # --- Radix Sort Timing ---
        gc.disable() #stop GC 
        start = time.perf_counter() 
        radix_sort(data)
        r_time = time.perf_counter() - start
        gc.enable() # re-enable it

        # --- Standard Sort Timing ---
        gc.disable()
        start = time.perf_counter()
        data_copy.sort()
        s_time = time.perf_counter() - start
        gc.enable()

        # Calculate Growth Ratio
        r_ratio = f"{r_time/prev_radix:.2f}x" if prev_radix > 0 else "-"
        s_ratio = f"{s_time/prev_std:.2f}x" if prev_std > 0 else "-"

        print(f"{N:<10} | {r_time:<10.4f} | {r_ratio:<6} | {s_time:<12.4f} | {s_ratio:<6}")
        
        prev_radix = r_time
        prev_std = s_time

if __name__ == "__main__":
    run_benchmark()