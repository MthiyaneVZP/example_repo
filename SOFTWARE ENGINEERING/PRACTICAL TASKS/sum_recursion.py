def sum_up_to_index(numbers, index):
    """
    Recursively sums all numbers in a list up to and including the given index.
    
    Args:
        numbers: A list of integers
        index: The index point up to which to sum (inclusive)
    
    Returns:
        The sum of all numbers from index 0 to the given index (inclusive)
    """
    # Base case: when index is 0, return the first element
    if index == 0:
        return numbers[0]
    
    # Recursive case: sum the current element with the sum of all previous elements
    return numbers[index] + sum_up_to_index(numbers, index - 1)


# Example usage
if __name__ == "__main__":
    # Test the function
    test_list = [1, 2, 3, 4, 5]
    
    # Sum up to index 2 (should be 1 + 2 + 3 = 6)
    result = sum_up_to_index(test_list, 2)
    print(f"Sum up to index 2: {result}")
    
    # Sum up to index 4 (should be 1 + 2 + 3 + 4 + 5 = 15)
    result = sum_up_to_index(test_list, 4)
    print(f"Sum up to index 4: {result}")
    
    # Sum up to index 0 (should be 1)
    result = sum_up_to_index(test_list, 0)
    print(f"Sum up to index 0: {result}")
