#!/usr/bin/python3
"""Define a square with a validated size property."""


class Square:
    """Represent a square with an accessible and validated size."""

    def __init__(self, size=0):
        """Initialize the square through its size property."""
        self.size = size

    @property
    def size(self):
        """Return the square's side length."""
        return self.__size

    @size.setter
    def size(self, value):
        """Set the side length after validating its type and value."""
        if not isinstance(value, int):
            raise TypeError("size must be an integer")
        if value < 0:
            raise ValueError("size must be >= 0")
        self.__size = value

    def area(self):
        """Return the current area of the square."""
        return self.__size ** 2
