def find_largest(numbers):
    """
    Recursively finds the largest number in a list of integers.
    
    Args:
        numbers: A list of integers
        
    Returns:
        The largest number in the list
    """
    # Base case: if list has only one element, return it
    if len(numbers) == 1:
        return numbers[0]
    
    # Recursive case: find largest in rest of list, then compare with first element
    rest_largest = find_largest(numbers[1:])
    
    # Return the larger of first element vs largest of rest
    if numbers[0] > rest_largest:
        return numbers[0]
    else:
        return rest_largest


# Test the function
if __name__ == "__main__":
    # Test cases
    print(find_largest([1, 2, 3, 4, 5]))  # Output: 5
    print(find_largest([5, 4, 3, 2, 1]))  # Output: 5
    print(find_largest([3, 3, 3, 3]))     # Output: 3
    print(find_largest([-1, -5, -3]))     # Output: -1
    print(find_largest([42]))             # Output: 42