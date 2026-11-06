import random
# Goals:
# Generate random mazes.

# One cell is 5 characters across and 3 characters down. 
# +---+
# |   |
# +---+

# S indicates the start of the maze and E indicates the end of the maze

def generate_maze(width, height):
    # Initialize the maze with walls
    maze = [[' ' for _ in range(width * 5 + 1)] for _ in range(height * 3 + 1)]

    # Create the outer walls
    for i in range(height * 3 + 1):
        for j in range(width * 5 + 1):
            if i % 3 == 0:
                if j % 5 == 0:
                    maze[i][j] = '+'
                else:
                    maze[i][j] = '-'
            elif j % 5 == 0:
                maze[i][j] = '|'
    

    return maze

print("Generated Maze:")
for row in generate_maze(7, 7):
    print(''.join(row))
# Implement DFS and BFS maze-solving algorithms.
# Compare how different algorithms perform.
# Measure path length, execution time, and explored nodes.