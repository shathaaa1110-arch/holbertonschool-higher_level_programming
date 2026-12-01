#!/usr/bin/python3
"""Print text with paragraph breaks after selected punctuation."""


def text_indentation(text):
    """Trim each printed line and insert two newlines after punctuation."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    line = ""
    for character in text:
        if character in ".?:":
            print(line.strip() + character, end="\n\n")
            line = ""
        elif character == "\n":
            print(line.strip())
            line = ""
        else:
            line += character
    print(line.strip(), end="")
