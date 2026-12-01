#!/usr/bin/python3
"""Define an integer with reversed equality and inequality comparisons."""


class MyInt(int):
    """Keep integer behavior except for the two equality operators."""

    def __eq__(self, other):
        """Use the integer inequality operation for equality."""
        return int.__ne__(self, other)

    def __ne__(self, other):
        """Use the integer equality operation for inequality."""
        return int.__eq__(self, other)
