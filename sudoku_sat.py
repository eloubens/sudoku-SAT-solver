from helpers import parsePuzzle

EMPTY_CELL = "0"

GRID_DIMENSIONS = 9
CELL_NUMBER_RANGE = 9
VARIABLES_AMOUNT = GRID_DIMENSIONS * GRID_DIMENSIONS * CELL_NUMBER_RANGE


def convertToDIMACS(clauses):
    text = ["c DIMACS encoding START:", f"p cnf {VARIABLES_AMOUNT} {len(clauses)}"]
    for clause in clauses:
        strClause = [str(varNum) for varNum in clause]
        strClause.append("0")
        text.append(" ".join(strClause))
    text.append("c DIMACS end")
    return "\n".join(text)
    
    

def encode(input, extendedEncoding):
    grid = parsePuzzle(input) # for extra testing if needed
    clauses = []
    clauses += addDefinedCells(grid)
    clauses += addEachCellHasAtLeastOneNum()
    clauses += eachNumAtMostOnceInEachRow()
    clauses += eachNumAtMostOnceInEachCol()
    clauses += eachNumAtMostOnceInSmallGrid()
    if extendedEncoding:
        clauses += addEachCellHasAtMostOneNum()
        clauses += eachNumAtLeastOnceInEachRow()
        clauses += eachNumAtLeastOnceInEachCol()
        clauses += eachNumAtLeastOnceInSmallGrid()
    return clauses
    
# i, j, k in {1-9}
def convertToVarNum(i, j, k):
    return 81 * (i - 1) + 9 * (j - 1) + (k - 1) + 1 

# add given numbers from input as defined
def addDefinedCells(grid):
    clauses = []
    for i in range(9):
        for j in range(9):
            if grid[i][j] != EMPTY_CELL:
                clauses.append([convertToVarNum(i + 1, j + 1, int(grid[i][j]))]) # i, j in {0-8}
    return clauses

## MINIMAL ENCODINGS
def addEachCellHasAtLeastOneNum():
    clauses = []
    for x in range(1, 10):
        for y in range(1, 10):
            clause = []
            for z in range(1, 10):
                clause.append(convertToVarNum(x, y, z))
            clauses.append(clause)
    return clauses

def eachNumAtMostOnceInEachRow():
    clauses = []
    for y in range(1, 10):
        for z in range(1, 10):
            for x in range(1, 9):
                for i in range(x + 1, 10):
                    clauses.append([ -convertToVarNum(x, y, z),  -convertToVarNum(i, y, z)])
    return clauses

def eachNumAtMostOnceInEachCol():
    clauses = []
    for x in range(1, 10):
        for z in range(1, 10):
            for y in range(1, 9):
                for i in range(y + 1, 10):
                    clauses.append([ -convertToVarNum(x, y, z),  -convertToVarNum(x, i, z)])
    return clauses

def eachNumAtMostOnceInSmallGrid():
    clauses = []
    for z in range(1, 10):
        for i in range(3):
            for j in range(3):
                for x in range(1, 4):
                    for y in range(1, 4):
                        for k in range(y + 1, 4):
                            clauses.append([ -convertToVarNum(3 * i + x, 3 * j + y,  z),  -convertToVarNum(3 * i + x, 3 * j + k, z)])
                            for l in range(1,4):
                                clauses.append([ -convertToVarNum(3 * i + y, 3 * j + x,  z),  -convertToVarNum(3 * i + k, 3 * j + l, z)])
    return clauses


## EXTENDED ENCODINGS
def addEachCellHasAtMostOneNum():
    clauses = []
    for x in range(1, 10):
        for y in range(1, 10):
            for z in range(1, 9):
                for i in range(z+1, 10):
                    clauses.append([-convertToVarNum(x, y, z), -convertToVarNum(x, y, i)])
    return clauses

def eachNumAtLeastOnceInEachRow():
    clauses = []
    for y in range(1, 10):
        for z in range(1, 10):
                clause =[]
                for x in range(1, 10):
                    clause.append(convertToVarNum(x, y, z))
                clauses.append(clause)
    return clauses

def eachNumAtLeastOnceInEachCol():
    clauses = []
    for x in range(1, 10):
        for z in range(1, 10):
                clause =[]
                for y in range(1, 10):
                    clause.append(convertToVarNum(x, y, z))
                clauses.append(clause)
    return clauses

def eachNumAtLeastOnceInSmallGrid():
    clauses = []
    for z in range(1, 10): 
        for i in range(3):
            for j in range(3):
                clause = []
                for x in range(1, 4):
                    for y in range(1, 4):
                        clause.append(convertToVarNum(3 * i + x, 3 * j + y,  z))
                clauses.append(clause)
    return clauses