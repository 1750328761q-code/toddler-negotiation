"""Toddler's One-Line Negotiation entry generator."""

import os

def main():
    # The required entry line for the contest
    entry_line = "I will eat three bites, but the broccoli negotiates its own surrender."
    
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    
    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8", newline="") as f:
        f.write(entry_line)

if __name__ == "__main__":
    main()
