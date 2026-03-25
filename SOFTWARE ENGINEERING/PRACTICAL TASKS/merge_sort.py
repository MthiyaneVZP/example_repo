def merge_sort_by_length(arr):
    """
    Merge sort algorithm that sorts strings by length from longest to shortest.
    """
    if len(arr) <= 1:
        return arr
    
    # Divide the array into two halves
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]
    
    # Recursively sort both halves
    left_sorted = merge_sort_by_length(left_half)
    right_sorted = merge_sort_by_length(right_half)
    
    # Merge the sorted halves - longest to shortest (descending by length)
    return merge_by_length(left_sorted, right_sorted)


def merge_by_length(left, right):
    """
    Merge two lists, sorting by length in descending order (longest first).
    """
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        # Compare lengths - if left element is longer or equal, it comes first
        if len(left[i]) >= len(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    # Add remaining elements
    while i < len(left):
        result.append(left[i])
        i += 1
    
    while j < len(right):
        result.append(right[j])
        j += 1
    
    return result


# Test with 3 string lists of at least 10 elements each

# List 1: Random words of varying lengths
list1 = ["elephant", "cat", "programming", "ai", "computer", "sky", "javascript", "data", "hyperion", "moon", "star", "universe"]

# List 2: Various programming languages and terms
list2 = ["python", "java", "variables", "function", "algorithm", "database", "web", "react", "framework", "interface", "compiler"]

# List 3: Random nouns and adjectives
list3 = ["beautiful", "ocean", "mountain", "river", "sunshine", "rain", "cloud", "forest", "butterfly", "adventure", "journey", "dream"]

print("Original List 1:", list1)
sorted_list1 = merge_sort_by_length(list1)
print("Sorted List 1 (longest to shortest):", sorted_list1)
print()

print("Original List 2:", list2)
sorted_list2 = merge_sort_by_length(list2)
print("Sorted List 2 (longest to shortest):", sorted_list2)
print()

print("Original List 3:", list3)
sorted_list3 = merge_sort_by_length(list3)
print("Sorted List 3 (longest to shortest):", sorted_list3)
