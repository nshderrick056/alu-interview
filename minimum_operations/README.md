# Minimum Operations

## Description
This project contains a solution to the "Minimum Operations" coding challenge.

## Problem
In a text file, there is a single character `H`. Your text editor can execute only two operations in this file: **Copy All** and **Paste**. Given a number `n`, write a method that calculates the fewest number of operations needed to result in exactly `n` `H` characters in the file.

## Prototype
```python
def minOperations(n)
```

## Returns
- An integer representing the minimum number of operations
- Returns `0` if `n` is impossible to achieve

## Example
```
n = 9

H => Copy All => Paste => HH => Paste => HHH => Copy All => Paste => HHHHHH => Paste => HHHHHHHHH

Number of operations: 6
```

## Requirements
- Allowed editors: vi, vim, emacs
- All files interpreted/compiled on Ubuntu 14.04 LTS using python3 (version 3.4.3)
- All files should end with a new line
- First line of all files should be exactly `#!/usr/bin/python3`
- Code should be documented
- Code should use PEP 8 style (version 1.7.x)
- All files must be executable

## Repository
- GitHub repository: `alu-interview`
- Directory: `minimum_operations`
- File: `0-minoperations.py`
