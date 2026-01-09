# Find "Not X, But Y" Patterns

A Python script that searches for occurrences of the rhetorical pattern "not ____, but ____" in text files.

## Overview

This tool scans Markdown files (or other text files) for the common rhetorical construction where something is negated and then contrasted with an alternative. For example:

- "not the destination, but the journey"
- "not what you know, but who you know"

## Usage

### Basic Usage

Run the script from the command line:

```bash
python find-not-but.py
```

By default, it searches for `*.md` files in the `./corpus` directory.

### Configuration

Edit the script to change the search directory or file pattern:

```python
# Change the directory to search
search_dir = Path("./corpus")

# Change the file pattern (e.g., "*.txt" for text files)
file_pattern = "*.md"
```

### Using as a Module

You can also import the functions in your own scripts:

```python
from pathlib import Path
from find_not_but import find_not_but_patterns, find_in_file, find_in_directory

# Search in a string
text = "It's not the size, but the motion."
matches = find_not_but_patterns(text)

# Search in a single file
matches = find_in_file(Path("myfile.md"))

# Search in a directory
matches = find_in_directory(Path("./corpus"), "*.md")
```

## Output

The script produces a formatted report showing:

- File name
- Line number
- The "NOT" part (what is negated)
- The "BUT" part (the contrast)

Example output:

```
Found 3 occurrences:

================================================================================

📄 example.md
----------------------------------------

  [1] Line 12:
      NOT: "the words"
      BUT: "the meaning"

  [2] Line 45:
      NOT: "speed"
      BUT: "direction"

================================================================================
Total: 2 matches across 1 files
```

## Requirements

- Python 3.9+
- No external dependencies (uses only standard library)

## Project Structure

```
.
├── find-not-but.py    # Main script
├── corpus/            # Directory containing text files to search
│   ├── fragmentos.md
│   ├── lisbon_evening.md
│   └── lisbon_morning.md
└── README.md
```

## License

MIT
