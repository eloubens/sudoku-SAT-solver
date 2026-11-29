from helpers import convertToVarNum

## EXTENDED ENCODINGS
def addEachCellHasAtMostOneNum():
    clauses = []
    for x in range(1, 10):
        for y in range(1, 10):
            for z in range(1, 9):
                for i in range(z + 1, 10):
                    clauses.append([
                        -convertToVarNum(x, y, z),
                        -convertToVarNum(x, y, i)
                        ])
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