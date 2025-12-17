#!/usr/bin/python
"""
Script to replace characters copied from mido waawi pulaar 
with the proper characters

The script does the following:
    - opens the file
    - reads the content
    - replaces any occurrences of the characters using the CHARACTER_MAP
    - writes the updated text to the same file

Character mappings:
    - ý → ƴ
    - ð → ɗ  
    - å → ɓ
    - ø → ŋ

Usage:
    pulaar-replace.py input-file.txt
"""

import sys

CHAR_MAP = {
    "ý": "ƴ",
    "ð": "ɗ",
    "å": "ɓ",
    "ø": "ŋ",
}


def replace(s: str, map: dict) -> str:
    """
    Replaces the characters in a string
    using a hashmap of old/new key/value pairs

    Args:
        s (str): the string that needs characters replaced
        map (dict): the map of old values to new values

    Returns:
        str: The updated string with replaced characters
    """
    translationTable = str.maketrans(map)
    return s.translate(translationTable)


if __name__ == "__main__":
    try:
        filename = sys.argv[1]

        # Read the file first
        with open(filename, 'r') as file:
            content = file.read()

        # Process the content
        fixed_content = replace(content, CHAR_MAP)

        # Write it back
        with open(filename, 'w') as file:
            file.write(fixed_content)

    except IndexError:
        print("Error: please provide a file")
    except Exception as error:
        print(f"Error: {error}, {type(error)}")
