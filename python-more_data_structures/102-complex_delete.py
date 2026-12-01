#!/usr/bin/python3
"""Delete every dictionary entry whose value matches the requested value."""


def complex_delete(a_dictionary, value):
    """Modify and return the same dictionary, preserving unmatched entries."""
    for key in list(a_dictionary):
        if a_dictionary[key] == value:
            del a_dictionary[key]
    return a_dictionary
