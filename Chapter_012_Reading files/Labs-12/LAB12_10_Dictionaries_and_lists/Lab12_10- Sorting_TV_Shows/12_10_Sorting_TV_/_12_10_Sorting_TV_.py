
"""
====================================================================
                    SORTING TV SHOWS APPLICATION
====================================================================

Student: Jenny Wolf
Course: CSC 1019 - Introduction to Programming (Python)
Assignment: 12.10 LAB - Sorting TV Shows
Date: 07 November 2026

Description:
    This program reads TV show information from a text file.
    Each TV show is associated with a number of seasons.

    The program:
    1. Reads the input file.
    2. Stores the data in a dictionary.
    3. Creates output_keys.txt sorted by season count.
    4. Creates output_titles.txt sorted alphabetically
       in reverse order.

Files Used:
    - file1.txt
    - file2.txt
    - file3.txt

Output Files:
    - output_keys.txt
    - output_titles.txt
====================================================================
"""

# ================================================================
# INPUT SECTION
# ================================================================

print("=" * 60)
print("              TV SHOW SORTING PROGRAM")
print("=" * 60)

input_file = input("\nEnter input filename: ")

# ================================================================
# FILE READING SECTION
# ================================================================

with open(input_file, "r") as file:
    lines = file.readlines()

# ================================================================
# DICTIONARY CREATION SECTION
# Key   = Number of seasons
# Value = List of TV shows
# ================================================================

shows = {}

for i in range(0, len(lines), 2):
    seasons = int(lines[i].strip())
    title = lines[i + 1].strip()

    if seasons not in shows:
        shows[seasons] = []

    shows[seasons].append(title)

# ================================================================
# CREATE output_keys.txt
# Sort by season count (largest to smallest)
# ================================================================

with open("output_keys.txt", "w") as outfile:
    for seasons in sorted(shows.keys(), reverse=True):

        outfile.write(f"{seasons}: ")
        outfile.write("; ".join(shows[seasons]))
        outfile.write("\n")

# ================================================================
# BUILD TITLE LIST
# ================================================================

titles = []

for show_list in shows.values():
    titles.extend(show_list)

# ================================================================
# SORT TITLES
# ================================================================

titles.sort(reverse=True)

# ================================================================
# CREATE output_titles.txt
# ================================================================

with open("output_titles.txt", "w") as outfile:
    for title in titles:
        outfile.write(title + "\n")

# ================================================================
# COMPLETION MESSAGE
# ================================================================

print("\n" + "=" * 60)
print("Files Created Successfully")
print("=" * 60)
print("output_keys.txt")
print("output_titles.txt")
print("=" * 60)