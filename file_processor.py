#!/usr/bin/env python3

import sys
import os
from typing import NoReturn

from annotation_processor import process_annotation_str

def process_file(input_path: str) -> None:
    # Check if the input file exists
    if not os.path.exists(input_path):
        print(f"Error: File '{input_path}' does not exist.")
        sys.exit(1)

    # Read the input file
    try:
        with open(input_path, 'r') as file:
            content: str = file.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)

    modified_content: str = process_annotation_str(content)

    # Generate output filename
    base_name: str = os.path.splitext(input_path)[0]
    output_path: str = f"{base_name}_modified.txt"

    # Write the modified content to the output file
    try:
        with open(output_path, 'w') as file:
            file.writelines(modified_content)
        print(f"Successfully wrote modified content to: {output_path}")
    except Exception as e:
        print(f"Error writing to output file: {e}")
        sys.exit(1)

def main():
    # Check if a file path was provided
    if len(sys.argv) != 2:
        print("Usage: python file_processor.py <input_file_path>")
        sys.exit(1)

    input_path: str = sys.argv[1]
    process_file(input_path)

def process_test_file():
    # Use Desktop directory
    desktop_dir = os.path.join(os.path.expanduser('~'), 'Desktop')
    fname = 'TEST_FILE.txt'
    fpath = os.path.join(desktop_dir, fname)
    
    if not os.path.exists(fpath):
        print(f"Error: File not found on Desktop: {fpath}")
        sys.exit(1)
    
    print(f"Processing file: {fpath}")
    process_file(fpath)

if __name__ == "__main__":
    main()
    # process_test_file()
