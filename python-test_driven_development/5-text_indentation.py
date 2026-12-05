#!/usr/bin/python3
"""Provide text formatting with blank lines after selected punctuation."""


def text_indentation(text):
    """Print text with two newlines after periods, questions and colons."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    line = ""
    for char in text:
        if char in ".?:":
            print((line + char).strip(" "), end="\n\n")
            line = ""
        elif char == "\n":
            print(line.strip(" "))
            line = ""
        else:
            line += char
    print(line.strip(" "), end="")
