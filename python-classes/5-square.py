#!/usr/bin/python3
"""Define a square that can display itself in the terminal."""


class Square:
    """Represent a square using its size, area and printed shape."""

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

    def my_print(self):
        """Print the square using hash characters."""
        if self.__size == 0:
            print()
        else:
            for _ in range(self.__size):
                print("#" * self.__size)
