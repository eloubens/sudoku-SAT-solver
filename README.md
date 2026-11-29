# sudoku-SAT-solver
Name: Elizabeth Loubenski

ID: 20941189

A collection of executables that solve a sudoku puzzle. 

`sud2sat` ( or `sud2sat1` for extended encodings) convert a sudoku puzzle into a CNF formula. After feeding the formula to `minisat` (a SAT solver), `sat2sud` (or `sat2sud1` for extended encodings) then displays the solved sudoku puzzle visually.

## Contents
| File | Description |
|------|--------|
|`sud2sat`| Reads a Sudoku puzzle from STDIN and outputs a CNF formula (in DIMACS format) to STDOUT using just the **minimal encodings**.|
|`sat2sud`| Reads output produced by `miniSAT` from STDIN (CNF formula constructed using **minimal encodings**), and outputs the solved sudoku puzzle to STDOUT.|
|`sud2sat1`| Same as `sud2sat` using **extended encodings**.|
|`sat2sud1`| Same as `sat2sud` using **extended encodings**.|
| `report.pdf`| A report detailing background information, implementation details, and test results.
| `README.md`| This file.
| `Makefile`| A makefile that runs the commands to make the executable files runnable.
|`sudoku_sat.py`| Main implementation details, wrapped by `sud2sat`, `sud2sat1`, `sat2sud`, and `sat2sud1`. |
|`minimalEncodings.py`| Helper functions to construct the CNF clauses using the **minimal encodings**. |
|`extendedEncodings.py`| Helper functions to construct the CNF clauses using the **extended encodings**.|
|`helpers.py`| Implementation helper functions; parsing, format, conversions.|


## Requirements

- **python3** : The program was written and tested using `Python 3.15.2` on macOS.
- **No compilation needed** : The executables are Python scripts starting with `#! /usr/bin/env python3`.
- **minisat**: This is the CNF formula satisfiabilty solver. It must be installed seperately on your OS. You can install it using homebrew by running `brew install minisat`.
- If you get a `permission denied` error, make the scripts runnable by either executing Option 1 (run the commands) or Option 2 (run a makefile that contains the commands) in your terminal :

Option 1)
```bash
$ chmod +x sud2sat sat2sud sud2sat1 sat2sud1
```
Option 2)
```bash
$ make 
```
## Usage Example
 
**Minimal encoding:**
 
```bash
# convert sudoku puzzle into a cnf formula
./sud2sat < puzzle.txt > puzzle.cnf
# minisat assigns a solution to the formula
minisat puzzle.cnf assign.txt > stat.txt
# convert formula to solved sudoku puzzle
./sat2sud < assign.txt > solution.txt
```
 
**Extended encoding:**
 
```bash
./sud2sat1 < puzzle.txt > puzzle.cnf
minisat puzzle.cnf assign.txt > stat.txt
./sat2sud1 < assign.txt > solution.txt
```
**Example With Visible Input/Output:**
 
```
$ cat puzzle.txt
...1.5...
14....67.
.8...24..
.63.7..1.
9.......3
.1..9.52.
..72...8.
.26....35
...4.9...
$ ./sud2sat <puzzle.txt >puzzle.cnf
$ minisat puzzle.cnf assign.txt >stat.txt
$ ./sat2sud <assign.txt >solution.txt
$ cat solution.txt
672 145 398
145 983 672
389 762 451
263 574 819
958 621 743
714 398 526
597 236 184
426 817 935
831 459 267
```

 
## Input / Output Format of Combined Executables
 
**Input:** 81 characters (see `puzzle.txt` for an example). Digits `1`-`9` are the valid entries for the sudoku puzzle. `0`, `.`, `*`, and `?` mean blank. Whitespace and newlines are ignored.
 
**Output:** 9 rows of 9 digits, grouped in threes (see `solution.txt` for an example).
 
 **How minisat works:** after running ` minisat puzzle.cnf assign.txt > stat.txt`, 
 
 `assign.txt` will consist of one of the following options:
 1.  The first line containing "UNSAT", if the formula is unsatisfiable.
 2. The first line containing "SAT", and the second line containing a satisfiable assignment: a sequence of positive and negative variable numbers followed by 0. Positive numbers indicate the variable is assigned true. Negative numbers indicate that the variable is assigned false. 

 `stat.txt` will consist of various information and statistics about the execution of the command.
 