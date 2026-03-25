# Given list
unsorted_list = [27, -3, 4, 5, 35, 2, 1, -40, 7, 18, 9, -1, 16, 100]

# 1. For an unsorted list, Linear Search is the appropriate algorithm because:
#    - Binary search requires the list to be sorted first
#    - Linear search works on both sorted and unsorted lists
#    - It checks each element one by one until the target is found


def linear_search(target, items):
    """
    Linear search algorithm - iterates through each element sequentially.
    This is appropriate for unsorted lists like the given one.
    """
    for index, item in enumerate(items):
        if item == target:
            return index
    return None


# Search for 9 in the unsorted list using Linear Search
target = 9
result = linear_search(target, unsorted_list)

print(f"Original list: {unsorted_list}")
print(f"Linear Search for {target}: Found at index {result}")


# 3. Insertion Sort implementation
def insertion_sort(arr):
    """
    Insertion sort algorithm - builds the sorted list one element at a time.
    Efficient for small datasets or nearly sorted lists.
    """
    sorted_list = arr.copy()  # Create a copy to avoid modifying original
    
    for i in range(1, len(sorted_list)):
        key = sorted_list[i]
        j = i - 1
        
        # Move elements greater than key to one position ahead
        while j >= 0 and sorted_list[j] > key:
            sorted_list[j + 1] = sorted_list[j]
            j -= 1
        
        sorted_list[j + 1] = key
    
    return sorted_list


sorted_list = insertion_sort(unsorted_list)
print(f"\nSorted list (Insertion Sort): {sorted_list}")


# 4. Binary Search on the sorted list - a different algorithm from linear search
#    Binary search is appropriate for sorted lists and is efficient for large datasets


def binary_search(target, items):
    """
    Binary search algorithm - divides the search interval in half each time.
    Requires a sorted list to work correctly.
    This is appropriate for:
    - Large sorted datasets
    - When multiple searches need to be performed
    - Database lookups
    - Dictionary/phonebook lookups
    """
    low, high = 0, len(items) - 1
    
    while high >= low:
        mid = (low + high) // 2
        
        if items[mid] == target:
            return mid
        elif items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    
    return None


# Search for 9 in the sorted list using Binary Search
result = binary_search(target, sorted_list)
print(f"\nBinary Search for {target} in sorted list: Found at index {result}")

# Real-world usage comment:
# Binary search is widely used in real-world applications such as:
# - Database indexing and queries
# - Searching in sorted files/dictionaries
# - Auto-complete/type-ahead suggestions
# - Finding correct position in sorted data structures
