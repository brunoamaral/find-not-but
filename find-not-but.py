#!/usr/bin/env python3
"""
Find all occurrences of "not ____, but ____" patterns in text files.
"""

import re
from pathlib import Path


def find_not_but_patterns(text: str) -> list[dict]:
    """
    Find all "not X, but Y" patterns in text.
    
    Returns a list of dicts with match info.
    """
    # Pattern explanation:
    # - "not " followed by some words (non-greedy)
    # - comma (optional whitespace around it)
    # - "but " followed by some words until sentence boundary
    pattern = r'not\s+(.+?)\s*,\s*but\s+(.+?)(?=[.!?;]|$|\n)'
    
    matches = []
    for match in re.finditer(pattern, text, re.IGNORECASE):
        matches.append({
            'full_match': match.group(0),
            'not_part': match.group(1).strip(),
            'but_part': match.group(2).strip(),
            'start': match.start(),
            'end': match.end()
        })
    
    return matches


def find_in_file(filepath: Path) -> list[dict]:
    """
    Find all patterns in a single file.
    """
    text = filepath.read_text(encoding='utf-8')
    matches = find_not_but_patterns(text)
    
    # Add line numbers
    lines = text.split('\n')
    for match in matches:
        # Count newlines before match to get line number
        line_num = text[:match['start']].count('\n') + 1
        match['line'] = line_num
        match['file'] = filepath.name
    
    return matches


def find_in_directory(directory: Path, pattern: str = "*.md") -> list[dict]:
    """
    Find all patterns in all matching files in a directory.
    """
    all_matches = []
    for filepath in sorted(directory.glob(pattern)):
        matches = find_in_file(filepath)
        all_matches.extend(matches)
    return all_matches


def print_report(matches: list[dict]) -> None:
    """
    Print a formatted report of all matches.
    """
    if not matches:
        print("No matches found.")
        return
    
    print(f"Found {len(matches)} occurrences:\n")
    print("=" * 80)
    
    current_file = None
    for i, match in enumerate(matches, 1):
        if match['file'] != current_file:
            current_file = match['file']
            print(f"\n📄 {current_file}")
            print("-" * 40)
        
        print(f"\n  [{i}] Line {match['line']}:")
        print(f"      NOT: \"{match['not_part']}\"")
        print(f"      BUT: \"{match['but_part']}\"")
    
    print("\n" + "=" * 80)
    print(f"Total: {len(matches)} matches across {len(set(m['file'] for m in matches))} files")


# === MAIN ===
if __name__ == "__main__":
    # Configure the directory to search
    # Change this path to match your setup
    search_dir = Path("./corpus")  # Current directory
    
    # Or use an absolute path:
    # search_dir = Path("/path/to/your/corpus")
    
    # Find all markdown files
    file_pattern = "*.md"
    
    print(f"Searching for 'not X, but Y' patterns in {search_dir.absolute()}")
    print(f"File pattern: {file_pattern}\n")
    
    matches = find_in_directory(search_dir, file_pattern)
    print_report(matches)
