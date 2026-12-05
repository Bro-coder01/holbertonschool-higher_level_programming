#!/usr/bin/python3
"""Provide a function for displaying a square of hash characters."""


def print_square(size):
    """Print a square of the specified non-negative integer size."""
    if not isinstance(size, int):
        raise TypeError("size must be an integer")
    if size < 0:
        raise ValueError("size must be >= 0")
    for _ in range(size):
        print("#" * size)
