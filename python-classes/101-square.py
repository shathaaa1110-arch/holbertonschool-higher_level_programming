#!/usr/bin/python3
"""Represent a positioned square as a printable string."""


class Square:
    """Describe a square using a validated size and drawing position."""

    def __init__(self, size=0, position=(0, 0)):
        """Initialize a square and validate both optional attributes."""
        self.size = size
        self.position = position

    @property
    def size(self):
        """Return the current side length."""
        return self.__size

    @size.setter
    def size(self, value):
        """Require a nonnegative integer side length."""
        if not isinstance(value, int):
            raise TypeError("size must be an integer")
        if value < 0:
            raise ValueError("size must be >= 0")
        self.__size = value

    @property
    def position(self):
        """Return the horizontal and vertical drawing offsets."""
        return self.__position

    @position.setter
    def position(self, value):
        """Require a pair of nonnegative integer coordinates."""
        if (not isinstance(value, tuple) or len(value) != 2 or
                not all(isinstance(n, int) and n >= 0 for n in value)):
            raise TypeError("position must be a tuple of 2 positive integers")
        self.__position = value

    def area(self):
        """Return the area of this square."""
        return self.__size ** 2

    def __str__(self):
        """Build the drawing without printing or changing the square."""
        if self.__size == 0:
            return ""
        row = " " * self.__position[0] + "#" * self.__size
        return "\n" * self.__position[1] + "\n".join([row] * self.__size)

    def my_print(self):
        """Print the positioned square with a final newline."""
        print(self)
