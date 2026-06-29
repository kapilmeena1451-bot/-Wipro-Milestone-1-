import re
from collections import Counter

file_name = input("Enter the file name: ")

with open(file_name, 'r') as f:
    lines = f.readlines()

num_lines = len(lines)

if num_lines > 12:
    hour = num_lines - 12
    period = "PM"
else:
    hour = num_lines
    period = "AM"

words = re.findall(r'\b[a-zA-Z]+\b', ' '.join(lines))
word_count = Counter(word.lower() for word in words)
most_common_word = word_count.most_common(1)[0][0]

print(f"Meeting time: {hour} {period}")
print(f"Meeting place: {most_common_word.capitalize()} Street")