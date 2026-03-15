import requests
import re


def print_grid_from_google_doc(url):
    """
    Fetches a Google Doc, parses character coordinates, and prints a 2D grid.
    
    Args:
        url: String containing the URL for the Google Doc
    
    The function handles multiple Google Doc URL formats and extracts character
    coordinates to build and display a 2D grid.
    """
    text = None
    
    # Method 1: Try fetching as published doc with user agent
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        html = response.text
        
        # Extract text content from HTML spans
        text_matches = re.findall(r'<span[^>]*>([^<]+)</span>', html)
        if text_matches:
            text = '\n'.join(text_matches)
    except Exception as e:
        pass
    
    # Method 2: Try export URL for regular Google Docs
    if not text:
        try:
            # Extract document ID from various URL formats
            doc_id_match = re.search(r'/document/d/([a-zA-Z0-9-_]+)', url)
            if doc_id_match:
                doc_id = doc_id_match.group(1)
                export_url = f'https://docs.google.com/document/d/{doc_id}/export?format=txt'
                response = requests.get(export_url)
                response.raise_for_status()
                text = response.text
        except Exception as e:
            pass
    
    # Method 3: Try plain text URL if provided
    if not text:
        try:
            response = requests.get(url)
            response.raise_for_status()
            text = response.text
        except Exception as e:
            pass
    
    if not text:
        raise ValueError("Could not fetch document content. Please ensure the URL is accessible.")
    
    # Parse the document to extract character and coordinate data
    # The data comes in table format with 3 columns:
    # x-coordinate, Character, y-coordinate
    # Each value is on its own line, so we need to group every 3 lines
    lines = text.strip().split('\n')
    
    # Skip header lines - find where actual data starts
    start_idx = 0
    for i, line in enumerate(lines):
        if 'y-coordinate' in line.lower():
            start_idx = i + 1
            break
    
    characters = []
    i = start_idx
    while i < len(lines):
        # Try to read 3 consecutive lines as x, char, y
        if i + 2 < len(lines):
            try:
                x_str = lines[i].strip()
                char_str = lines[i + 1].strip()
                y_str = lines[i + 2].strip()
                
                # Parse x and y as integers
                x = int(x_str)
                y = int(y_str)
                
                # Character is the middle value
                if char_str:
                    characters.append((char_str, x, y))
                
                i += 3
            except (ValueError, IndexError):
                # Skip this group if parsing fails
                i += 1
        else:
            break
    
    if not characters:
        print("No valid character data found in document")
        return
    
    # Find the dimensions of the grid
    max_x = max(x for _, x, _ in characters)
    max_y = max(y for _, _, y in characters)
    
    # Create a 2D grid filled with spaces
    # y increases downward (row index), x increases rightward (column index)
    # (0, 0) is at top-left corner
    grid = [[' ' for _ in range(max_x + 1)] for _ in range(max_y + 1)]
    
    # Place characters in the grid at their specified positions
    for char, x, y in characters:
        grid[y][x] = char
    
    # Print the grid row by row
    for row in grid:
        print(''.join(row))


if __name__ == "__main__":
    # Example usage - replace with your Google Doc URL
    # The document should contain lines in format: character x y
    # For example:
    # █ 0 0
    # █ 0 1
    # █ 0 2
    # etc.
    
    example_url = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"
    
    try:
        print_grid_from_google_doc(example_url)
    except Exception as e:
        print(f"Error: {e}")
        print("\nNote: If the example URL is not accessible, please provide your own Google Doc URL.")
        print("The document should be published and contain lines in the format: character x y")
