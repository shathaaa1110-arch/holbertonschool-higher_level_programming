#!/usr/bin/python3
"""Add an attribute to objects that support arbitrary instance attributes."""


def add_attribute(obj, name, value):
    """Reject objects without a writable instance attribute dictionary."""
    if not hasattr(obj, "__dict__"):
        raise TypeError("can't add new attribute")
    setattr(obj, name, value)
