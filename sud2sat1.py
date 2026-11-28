#!/usr/bin/env python3

import sys
from sudoku_sat import encode
from sudoku_sat import convertToDIMACS

def main():
    clauses = encode(sys.stdin.read(), extendedEncoding=True)
    print(convertToDIMACS(clauses))
    
if __name__ == "__main__":
    main()

