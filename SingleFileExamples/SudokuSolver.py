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

def solve_naked_singles(grid):
    # Flag any changes
    changed = False
    # Iterate through each cell in the grid
    for row in range(9):
        for col in range(9):
            # If the cell is empty (0), check for possible numbers
            if grid[row][col] == 0:
                possible_numbers = []
                for num in range(1, 10):
                    if is_valid(grid, row, col, num):
                        possible_numbers.append(num)
                # If there's only one possible number, fill it in
                if len(possible_numbers) == 1:
                    grid[row][col] = possible_numbers[0]
                    changed = True
    return changed

# Storage for the Sudoku grid
matrix = [[0 for _ in range(9)] for _ in range(9)]

# Populate the Sudoku grid with some initial values (0 represents empty cells)
matrix = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

print("Initial Sudoku Grid:")
# Print the initial Sudoku grid
print_grid(matrix)
# Check if the initial Sudoku grid is valid
if is_valid_sudoku(matrix):
    print("\nThe initial Sudoku grid is valid.")
else:
    print("\nThe initial Sudoku grid is not valid.")

foundTile = True
numberOfTilesFound = 0

while (foundTile):
    foundTile = solve_naked_singles(matrix)
    if foundTile:
        numberOfTilesFound += 1

print("\nSudoku Grid after solving naked singles:")
print_grid(matrix)
if is_valid_sudoku(matrix):
    print("\nThe updated Sudoku grid is valid.")
else:
    print("\nThe updated Sudoku grid is not valid.")
print(f"\nNumber of tiles filled using naked singles: {numberOfTilesFound}")



# Things to determine what a tile number is
# Fill in tiles that have only one possible number
# Does not contain the number in the same row, column, or 3x3 box