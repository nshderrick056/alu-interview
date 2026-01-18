# Minimum Operations

## Problem Description

In a text file, there is a single character `H`. Your text editor can execute only two operations in this file: **Copy All** and **Paste**.

Given a number `n`, write a method that calculates the fewest number of operations needed to result in exactly `n` H characters in the file.

## Prototype

```python
def minOperations(n)
```

## Returns

- An integer representing the minimum number of operations
- If `n` is impossible to achieve, return `0`

## Example

For `n = 9`:

```
H => Copy All => Paste => HH => Paste => HHH => Copy All => Paste => HHHHHH => Paste => HHHHHHHHH
```

Number of operations: **6**

## Algorithm

The solution uses **prime factorization**. The minimum number of operations equals the sum of all prime factors of `n`.

### Why This Works

- Each prime factor represents a sequence of operations: Copy All + (factor - 1) Pastes
- For n = 9: factors are 3 × 3, so operations = 3 + 3 = 6
- For n = 12: factors are 2 × 2 × 3, so operations = 2 + 2 + 3 = 7

## Requirements

- Python 3.4.3 or higher
- PEP 8 style compliance (version 1.7.x)
- All files must be executable
- All files must end with a new line
- First line must be `#!/usr/bin/python3`

## Repository

- **GitHub repository**: alu-interview
- **Directory**: minimum_operations
- **File**: 0-minoperations.py
