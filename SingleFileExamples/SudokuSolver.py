# Function to print the Sudoku grid
def print_grid(grid):
    i = 0
    for row in grid:
        if (i % 3 == 0 and i != 0):
            print("-----------------")
        j = 0
        row_str = ""
        for num in row:
            if (j % 3 == 0 and j != 0):
                row_str +=  " | " + str(num)
            else:
                row_str += str(num)
            j += 1
        print(row_str)
        i += 1

# Function to see if the current number is in a valid position in the Sudoku grid
def is_valid(grid, row, col, num):
    # Check if the number is not in the current row and column
    for x in range(9):
        if (((grid[row][x] == num and col != x) or (grid[x][col] == num and row != x)) and num != 0):
            print(f"test {row} {col} {num} {x}")
            return False

    # Check if the number is not in the current 3x3 box
    start_row = row - row % 3
    start_col = col - col % 3
    for i in range(3):
        for j in range(3):
            if grid[i + start_row][j + start_col] == num and num != 0 and (i + start_row != row or j + start_col != col):
                return False
    return True

# Function to check if all cells in the Sudoku grid are valid placements
def is_valid_sudoku(grid):
    for row in range(9):
        for col in range(9):
            if not is_valid(grid, row, col, grid[row][col]):
                return False
    return True

# Storage for the Sudoku grid
matrix = [[0 for _ in range(9)] for _ in range(9)]

# Populate the Sudoku grid with some initial values (0 represents empty cells)
matrix[0][0] = 9
matrix[6][5] = 2
matrix[3][5] = 3
matrix[1][0] = 2
matrix[1][3] = 5

print("Initial Sudoku Grid:")
# Print the initial Sudoku grid
print_grid(matrix)
# Check if the initial Sudoku grid is valid
if is_valid_sudoku(matrix):
    print("\nThe initial Sudoku grid is valid.")
else:
    print("\nThe initial Sudoku grid is not valid.")