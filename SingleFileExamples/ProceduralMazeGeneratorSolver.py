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
    maze = [[' ' for _ in range(width * 4 + 1)] for _ in range(height * 2 + 1)]

    # Create the outer walls
    for i in range(height * 2 + 1):
        for j in range(width * 4 + 1):
            if j % 4 == 0:
                temp = random.choice(['-', ' '])
            elif i % 2 == 0:
                tempSide = random.choice(['|', ' '])

            if i == height * 2 - 1 and j == width * 4 - 2:
                maze[i][j] = 'E'
            if i == 1 and j == 2:
                maze[i][j] = 'S'

            if i % 2 == 0:
                if j % 4 == 0:
                    maze[i][j] = '+'
                else:
                    if i == height * 2 or i == 0:
                        maze[i][j] = '-'
                    else:
                        maze[i][j] = temp
            elif j % 4 == 0:
                if j == width * 4 or j == 0:
                    maze[i][j] = '|'
                else:
                    maze[i][j] = tempSide
    return maze

print("Generated Maze:")
for row in generate_maze(7, 7):
    print(''.join(row))

# Implement DFS and BFS maze-solving algorithms.
# Compare how different algorithms perform.
# Measure path length, execution time, and explored nodes.