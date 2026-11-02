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

# Storage for the Sudoku grid
matrix = [[0 for _ in range(9)] for _ in range(9)]

# Populate the Sudoku grid with some initial values (0 represents empty cells)
matrix[0][0] = 5
matrix[0][1] = 3
matrix[0][4] = 7
matrix[1][0] = 6
matrix[1][3] = 1

print("Initial Sudoku Grid:")
print_grid(matrix)
