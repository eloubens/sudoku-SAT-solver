from helpers import convertToVarNum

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
                    clauses.append([
                        -convertToVarNum(x, y, z),
                        -convertToVarNum(i, y, z)
                        ])
    return clauses

def eachNumAtMostOnceInEachCol():
    clauses = []
    for x in range(1, 10):
        for z in range(1, 10):
            for y in range(1, 9):
                for i in range(y + 1, 10):
                    clauses.append([
                        -convertToVarNum(x, y, z),
                        -convertToVarNum(x, i, z)
                        ])
    return clauses

def eachNumAtMostOnceInSmallGrid():
    clauses = []
    for z in range(1, 10):
        for i in range(3):
            for j in range(3):
                for x in range(1, 4):
                    for y in range(1, 4):
                        for k in range(y + 1, 4):
                            clauses.append([
                                -convertToVarNum(3 * i + x, 3 * j + y,  z),
                                -convertToVarNum(3 * i + x, 3 * j + k, z)
                                ])
                            for l in range(1, 4):
                                clauses.append([
                                    -convertToVarNum(3 * i + y, 3 * j + x,  z),
                                    -convertToVarNum(3 * i + k, 3 * j + l, z)
                                    ])
    return clauses
