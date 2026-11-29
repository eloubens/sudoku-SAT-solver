import minimalEncodings
import extendedEncodings
import helpers

# convert input from stdin to cnf formula
def encode(input, extendedEncoding):
    grid = helpers.parsePuzzle(input) # read in input to a grid; for extra visibility during testing
    clauses = []
    clauses += addDefinedCells(grid) # unit clauses
    clauses += minimalEncodings.addEachCellHasAtLeastOneNum()
    clauses += minimalEncodings.eachNumAtMostOnceInEachRow()
    clauses += minimalEncodings.eachNumAtMostOnceInEachCol()
    clauses += minimalEncodings.eachNumAtMostOnceInSmallGrid()
    if extendedEncoding:
        clauses += extendedEncodings.addEachCellHasAtMostOneNum()
        clauses += extendedEncodings.eachNumAtLeastOnceInEachRow()
        clauses += extendedEncodings.eachNumAtLeastOnceInEachCol()
        clauses += extendedEncodings.eachNumAtLeastOnceInSmallGrid()
    return clauses

# add given numbers in the puzzle input as unit clauses
def addDefinedCells(grid):
    emptyCell = 0
    clauses = []
    for i in range(9):
        for j in range(9):
            if grid[i][j] != emptyCell:
                # i, j in {0-8}, convertToVarNum() takes in {1-9}
                clauses.append([helpers.convertToVarNum(i + 1, j + 1, int(grid[i][j]))]) 
    return clauses

# convert truth assignment of CNF formula to a visibly solved sudoku puzzle
def decode(input):
    lines = input.splitlines()
    if lines[0] == "UNSAT":
        return "UNSAT"
    
    varNums = [int(varNum) for varNum in lines[1].split()]
    grid = helpers.parseIntoGrid(varNums)
    return helpers.formatGridOutput(grid)
    