# utilities
import sys

def parsePuzzle(input):
    gridSize = 9
    # initialize grid (gridSize by gridSize) to all 0's 
    grid = [[0] * gridSize for _ in range(gridSize)]
    emptyCell = {"0", ".", "*", "?"}
    
    counter = 0
    for c in input:
        if c.isspace(): # skip whitespace, counter skips whitespace
            continue
        if counter >= gridSize * gridSize:
            sys.exit(f"error: input has more than {gridSize * gridSize} cells")
        if c not in emptyCell:
            row = counter // gridSize
            col =  counter % gridSize
            grid[row][col] = int(c) # store digits 1-9 in the grid
        counter += 1
            
    if counter != gridSize * gridSize:
        sys.exit(f"error: input has fewer than {gridSize * gridSize} cells")
    
    return grid
    
    