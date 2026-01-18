#!/usr/bin/python3
"""
Module for calculating minimum operations needed to achieve n characters.

This module provides a function to calculate the minimum number of
Copy All and Paste operations required to produce exactly n 'H' characters
in a text file, starting with a single 'H'.
"""


def minOperations(n):
    """
    Calculate the minimum number of operations to achieve n H characters.

    The function uses prime factorization to determine the minimum number
    of Copy All and Paste operations needed. Each prime factor represents
    a sequence of one Copy All followed by (factor-1) Paste operations.

    Args:
        n (int): The target number of 'H' characters.

    Returns:
        int: The minimum number of operations needed.
             Returns 0 if n is impossible to achieve (n <= 1).

    Example:
        >>> minOperations(9)
        6
        >>> minOperations(4)
        4
        >>> minOperations(12)
        7
    """
    if n <= 1:
        return 0

    operations = 0
    divisor = 2

    while n > 1:
        while n % divisor == 0:
            operations += divisor
            n //= divisor
        divisor += 1

    return operations
