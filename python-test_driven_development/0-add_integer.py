#!/usr/bin/python3
"""Provide integer addition with validation of numeric arguments.

Floating-point arguments are converted to integers before addition.
"""


def add_integer(a, b=98):
    """Return the sum of two arguments converted to integers.

    Raise TypeError if either argument is not an integer or float.
    """
    if not isinstance(a, (int, float)):
        raise TypeError("a must be an integer")
    if not isinstance(b, (int, float)):
        raise TypeError("b must be an integer")
    return int(a) + int(b)
