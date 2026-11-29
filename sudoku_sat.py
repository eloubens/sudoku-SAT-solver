import sys

import minimalEncodings
import extendedEncodings
import helpers

def encode(input, extendedEncoding):
    grid = helpers.parsePuzzle(input) # for extra testing if needed
    clauses = []
    clauses += addDefinedCells(grid)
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

# add given numbers from input as defined
def addDefinedCells(grid):
    emptyCell = 0
    clauses = []
    for i in range(9):
        for j in range(9):
            if grid[i][j] != emptyCell:
                clauses.append([helpers.convertToVarNum(i + 1, j + 1, int(grid[i][j]))]) # i, j in {0-8}
    return clauses

def decode(input):
    lines = input.splitlines()
    if lines[0] == "UNSAT":
        return "UNSAT"
    
    varNums = [int(varNum) for varNum in lines[1].split()]
    grid = helpers.parseIntoGrid(varNums)
    return helpers.formatGridOutput(grid)
    
    
        
        
        
      
      
        
    
    