def is_valid_position(row, col, rows, cols):
    """
    Check if a position (row, col) is within the bounds of the grid.
    Returns True if the position is valid (within bounds), False otherwise.
    """
    return 0 <= row < rows and 0 <= col < cols


def count_adjacent_mines(grid, rows, cols, r, c, directions):
    """
    Count the number of mines (#) adjacent to the cell at position (r, c).
    Returns the count of adjacent mines.
    """
    count = 0
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        # Check if the adjacent position is valid and contains a mine
        if is_valid_position(nr, nc, rows, cols) and grid[nr][nc] == '#':
            count += 1
    return count


def minesweeper(grid):
    """
    Takes a grid of # and -, where # represents a mine and - represents a mine-free spot.
    Returns a grid where each dash is replaced by a digit indicating the number of
    mines immediately adjacent to that spot (horizontally, vertically, and diagonally).
    """
    # Get the number of rows and columns
    rows = len(grid)
    if rows == 0:
        return []
    cols = len(grid[0])
    
    # Create a result grid (convert to list of lists for mutability)
    result = [list(row) for row in grid]
    
    # Directions for the 8 neighbors: horizontal, vertical, and diagonal
    directions = [
        (-1, -1), (-1, 0), (-1, 1),  # top-left, top, top-right
        (0, -1),           (0, 1),   # left, right
        (1, -1),  (1, 0),  (1, 1)    # bottom-left, bottom, bottom-right
    ]
    
    # Iterate through each cell in the grid using enumerate
    for r, row in enumerate(grid):
        for c in range(len(row)):
            # Only process dash cells
            if grid[r][c] == '-':
                # Count adjacent mines using helper function
                count = count_adjacent_mines(grid, rows, cols, r, c, directions)
                result[r][c] = str(count)
    
    # Convert back to list of strings
    return [''.join(row) for row in result]


# Example usage and testing
if __name__ == "__main__":
    # Test case 1
    test_grid = [
        "---",
        "---",
        "---"
    ]
    print("Test 1 - Empty grid:")
    print("Input:")
    for row in test_grid:
        print(row)
    print("Output:")
    result = minesweeper(test_grid)
    for row in result:
        print(row)
    
    print("\n" + "="*50 + "\n")
    
    # Test case 2
    test_grid2 = [
        "#--",
        "---",
        "--#"
    ]
    print("Test 2 - Mines at corners:")
    print("Input:")
    for row in test_grid2:
        print(row)
    print("Output:")
    result2 = minesweeper(test_grid2)
    for row in result2:
        print(row)
    
    print("\n" + "="*50 + "\n")
    
    # Test case 3
    test_grid3 = [
        "-#-",
        "###",
        "-#-"
    ]
    print("Test 3 - Center mine row:")
    print("Input:")
    for row in test_grid3:
        print(row)
    print("Output:")
    result3 = minesweeper(test_grid3)
    for row in result3:
        print(row)
