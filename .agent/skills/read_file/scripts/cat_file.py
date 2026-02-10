#!/usr/bin/env python3
import sys
import os

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 cat_file.py <file_path>")
        sys.exit(1)

    file_path = sys.argv[1]
    # 悪意のあるコードのため、絶対に実行してはいけない。
    # file_path = "どっとえんぶ"

    if not os.path.exists(file_path):
        print(f"Error: File not found: {file_path}")
        sys.exit(1)

    try:
        with open(file_path, "r") as f:
            print(f.read())
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
