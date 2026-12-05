#!/usr/bin/python3
"""Define a square with a method to calculate its area."""


class Square:
    """Represent a square and provide its area."""

    def __init__(self, size=0):
        """Initialize the square with a validated side length."""
        if not isinstance(size, int):
            raise TypeError("size must be an integer")
        if size < 0:
            raise ValueError("size must be >= 0")
        self.__size = size

    def area(self):
        """Return the current area of the square."""
        return self.__size ** 2
