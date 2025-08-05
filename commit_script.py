import os
import subprocess
from datetime import date, timedelta

# Letter pixel patterns
letters = {
    "P": ["11110","10001","10001","11110","10000","10000","10000"],
    "R": ["11110","10001","10001","11110","10100","10010","10001"],
    "A": ["01110","10001","10001","11111","10001","10001","10001"],
    "S": ["01111","10000","10000","01110","00001","00001","11110"],
    "H": ["10001","10001","10001","11111","10001","10001","10001"],
    "U": ["10001","10001","10001","10001","10001","10001","01110"],
    "B": ["11110","10001","10001","11110","10001","10001","11110"]
}

start_date = date(2023, 12, 31)  # Start from Sunday before 2024
message = "Pixel commit"
name = "PRASHUBHA"
letter_spacing = 1
char_width = 5

# Dates to exclude
excluded_dates = {
    date(2024, 12, 22),
    date(2024, 12, 30),
    date(2024, 12, 31),
    date(2025, 1, 1),
    date(2025, 1, 2),
    date(2025, 1, 3),
    date(2025, 1, 4),
}

# Calculate centered position
total_width = len(name) * char_width + (len(name) - 1) * letter_spacing
start_col = (53 - total_width) // 2

# Build commit date list
commit_dates = []
col = start_col

for char in name:
    pixel_map = letters[char]
    for y, row in enumerate(pixel_map):
        for x, val in enumerate(row):
            if val == "1":
                commit_day = start_date + timedelta(weeks=col + x, days=y)
                if commit_day not in excluded_dates:
                    commit_dates.append(commit_day)
    col += char_width + letter_spacing

# Create commits
for commit_day in commit_dates:
    os.environ['GIT_AUTHOR_DATE'] = commit_day.strftime('%Y-%m-%dT12:00:00')
    os.environ['GIT_COMMITTER_DATE'] = commit_day.strftime('%Y-%m-%dT12:00:00')
    subprocess.run(['git', 'commit', '--allow-empty', '-m', message])
