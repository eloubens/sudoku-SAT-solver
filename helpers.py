# utilities
import sys

GRID_DIMENSIONS = 9
CELL_NUMBER_RANGE = 9
VARIABLES_AMOUNT = GRID_DIMENSIONS * GRID_DIMENSIONS * CELL_NUMBER_RANGE    

# parses the puzzle into a grid.
def parsePuzzle(input):
    grid = [[0] * GRID_DIMENSIONS for _ in range(GRID_DIMENSIONS)] # initialize grid to all 0's 
    emptyCell = {"0", ".", "*", "?"}
    
    counter = 0
    for c in input:
        if c.isspace(): # skip whitespace, counter skips whitespace
            continue
        if c not in emptyCell:
            row = counter // GRID_DIMENSIONS
            col =  counter % GRID_DIMENSIONS
            grid[row][col] = int(c) # store digits 1-9 in the grid
        counter += 1
    return grid

# converts a {grid x coordinate, grid y coordinate, number at (x,y)} into 
# a unique number.
# i, j, k in {1-9}.
def convertToVarNum(i, j, k):
    return 81 * (i - 1) + 9 * (j - 1) + k

# reverses convertToVarNum. 
# n >= 0 is an indexed position.
# 0 <= i,j <= 8 is in an indexed cell position.
# 1 <= z <= 9. 
def convertToCellTriple(n):
    x = n // 81
    y = (n % 81) // 9
    z = (n % 9) # same as (n % 81 % 9) // 1 
    return (x , y , z + 1)

# formats clauses containing variable numbers (ints) into 
# a DIMACS formated CNF formula.
def convertToDIMACS(clauses):
    # add headings
    text = ["c DIMACS encoding START:", f"p cnf {VARIABLES_AMOUNT} {len(clauses)}"] 
    for clause in clauses:
        strClause = [str(varNum) for varNum in clause]
        strClause.append("0")
        text.append(" ".join(strClause))
    return "\n".join(text)
    
# converts an assignment to a CNF formula to a solved
# sudoku puzzle and returns its grid representation.
def parseIntoGrid(varNums):
    if len(varNums) != VARIABLES_AMOUNT + 1: # line ends with an added 0
        sys.exit(f"error: input doesn't have {VARIABLES_AMOUNT} variables")

    # initialize grid to all 0's 
    grid = [[0] * GRID_DIMENSIONS for _ in range(GRID_DIMENSIONS)]
    
    for i, varNum in enumerate(varNums):
        if varNum == 0: # sequence ends with a 0 terminal
            break
        if varNum > 0:
            x, y, z = convertToCellTriple(i)
            grid[x][y] = z 
    return grid

# formats a grid representing a sudoku puzzle in groups of 3s.
def formatGridOutput(grid):
    text = []
    for row in grid:
        formattedRow = []
        for x in range(0, GRID_DIMENSIONS, 3):
            triple = ""
            for i in range(x, x + 3):
                triple += str(row[i])
            formattedRow.append(triple)
        text.append(" ".join(formattedRow))
    return "\n".join(text)

    