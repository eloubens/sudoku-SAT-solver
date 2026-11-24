#!/usr/bin/env python3

import sys
from sudoku_sat import encode
encode(sys.stdin.read(), extendedEncoding=False)