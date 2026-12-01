#!/usr/bin/python3
"""Define squares that compare their areas."""


class Square:
    """Represent a square with an integer or floating point side length."""

    def __init__(self, size=0):
        """Initialize and validate the optional side length."""
        self.size = size

    @property
    def size(self):
        """Return the current side length."""
        return self.__size

    @size.setter
    def size(self, value):
        """Require a nonnegative numeric side length."""
        if not isinstance(value, (int, float)):
            raise TypeError("size must be a number")
        if value < 0:
            raise ValueError("size must be >= 0")
        self.__size = value

    def area(self):
        """Return the current square area."""
        return self.__size ** 2

    def __eq__(self, other):
        """Compare the two squares by area using ==."""
        if not isinstance(other, Square):
            return NotImplemented
        return self.area() == other.area()

    def __ne__(self, other):
        """Compare the two squares by area using !=."""
        if not isinstance(other, Square):
            return NotImplemented
        return self.area() != other.area()

    def __lt__(self, other):
        """Compare the two squares by area using <."""
        if not isinstance(other, Square):
            return NotImplemented
        return self.area() < other.area()

    def __le__(self, other):
        """Compare the two squares by area using <=."""
        if not isinstance(other, Square):
            return NotImplemented
        return self.area() <= other.area()

    def __gt__(self, other):
        """Compare the two squares by area using >."""
        if not isinstance(other, Square):
            return NotImplemented
        return self.area() > other.area()

    def __ge__(self, other):
        """Compare the two squares by area using >=."""
        if not isinstance(other, Square):
            return NotImplemented
        return self.area() >= other.area()
