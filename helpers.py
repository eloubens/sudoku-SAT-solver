# utilities
import sys

GRID_DIMENSIONS = 9
CELL_NUMBER_RANGE = 9
VARIABLES_AMOUNT = GRID_DIMENSIONS * GRID_DIMENSIONS * CELL_NUMBER_RANGE    

def parsePuzzle(input):
    # initialize grid to all 0's 
    grid = [[0] * GRID_DIMENSIONS for _ in range(GRID_DIMENSIONS)]
    emptyCell = {"0", ".", "*", "?"}
    
    counter = 0
    for c in input:
        if c.isspace(): # skip whitespace, counter skips whitespace
            continue
        if counter >= GRID_DIMENSIONS * GRID_DIMENSIONS:
            sys.exit(f"error: input has more than {GRID_DIMENSIONS * GRID_DIMENSIONS} cells")
        if c not in emptyCell:
            row = counter // GRID_DIMENSIONS
            col =  counter % GRID_DIMENSIONS
            grid[row][col] = int(c) # store digits 1-9 in the grid
        counter += 1
            
    if counter != GRID_DIMENSIONS * GRID_DIMENSIONS:
        sys.exit(f"error: input has fewer than {GRID_DIMENSIONS * GRID_DIMENSIONS} cells")
    
    return grid

# i, j, k in {1-9}
def convertToVarNum(i, j, k):
    return 81 * (i - 1) + 9 * (j - 1) + (k - 1) + 1 

def convertToCellTriple(n):
    x = n // 81
    y = (n % 81) // 9
    z = (n % 81 % 9)           # same as (n % 81 % 9) // 1 
    return (x , y , z + 1)   # formula adds a 1?????? x + 1 and y + 1 

def convertToDIMACS(clauses):
    text = ["c DIMACS encoding START:", f"p cnf {VARIABLES_AMOUNT} {len(clauses)}"]
    for clause in clauses:
        strClause = [str(varNum) for varNum in clause]
        strClause.append("0")
        text.append(" ".join(strClause))
    return "\n".join(text)
    
def parseIntoGrid(varNums):
    if len(varNums) != VARIABLES_AMOUNT + 1: # line ends with an added 0
        sys.exit(f"error: input doesn't have {VARIABLES_AMOUNT} variables")

    # initialize grid (GRID_DIMENSIONS by GRID_DIMENSIONS) to all 0's 
    grid = [[0] * GRID_DIMENSIONS for _ in range(GRID_DIMENSIONS)]
    
    for i, varNum in enumerate(varNums):
        if varNum == 0: # end of line reached
            break
        if varNum > 0:
            x, y, z = convertToCellTriple(i)
            # if x > 8:
            #     print(f"x is {x} for {i}")
            #     sys.exit()
            # elif y > 8:
            #     print(f"y is {y} for {i}")
            #     sys.exit()
            # elif z > 9:
            #     print(f"z is {z} for {i}")
            #     sys.exit()
            # else:
            #     print(f"{x} {y} {z} for {i}")
            
            # formula we're using is to have stricly positive numbers, need to go down. Kept it to keep consistnecy.
            grid[x][y] = z 
    return grid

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

    