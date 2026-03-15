# Google Doc Grid Parser

A Python utility that fetches a published Google Doc containing character coordinates and renders them as a 2D ASCII grid to reveal hidden messages.

## Overview

This tool takes a Google Doc URL as input, parses character position data from the document, and prints a grid visualization that displays uppercase letters forming a secret message.

## Features

- Fetches data from published Google Docs
- Supports multiple URL formats and access methods
- Parses table-formatted coordinate data
- Dynamically sizes grid based on coordinate ranges
- Correctly orients output with (0,0) at top-left corner

## Requirements

- Python 3.6+
- requests library

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```python
from google_doc_grid_final import print_grid_from_google_doc

# Provide a published Google Doc URL
url = "https://docs.google.com/document/d/e/YOUR_DOC_ID/pub"
print_grid_from_google_doc(url)
```

Or run directly:

```bash
python google_doc_grid_final.py
```

## Input Format

The Google Doc should contain character coordinate data in one of these formats:

**Format 1: Table with separate lines**
```
x-coordinate
Character
y-coordinate
87
░
0
78
█
3
...
```

**Format 2: Space-separated values**
```
character x y
█ 0 0
█ 0 1
...
```

## How It Works

1. **Fetch**: Retrieves the Google Doc content using multiple fallback methods
2. **Parse**: Extracts character and coordinate data from the document
3. **Build**: Creates a 2D grid array with proper dimensions
4. **Render**: Places characters at specified positions and prints the grid

## Coordinate System

- Origin (0, 0) is at the **top-left corner**
- X-axis increases **rightward** (columns)
- Y-axis increases **downward** (rows)

## Example Output

```
██░     ██░    ███████░  ██░           ███░ ██████░ ████████░
██░     ██░  ███░    ██░ ███░   ███░   ██░    ██░   ██░     ██░
██░     ██░ ███░          ██░  █████░ ███░    ██░   ██░      ██░
██████████░ ██░           ███░ ██░██░ ██░     ██░   ██░      ██░
```

## License

MIT License
