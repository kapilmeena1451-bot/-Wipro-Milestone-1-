# Find the longest word from the txt file contents

file_name = input("Enter the file name: ")

try:
    with open(file_name, 'r') as f:
        content = f.read()

    words = content.split()
    longest = max(words, key=len)
    print(f"\nLongest word: {longest} (Length: {len(longest)})")
except FileNotFoundError:
    print(f"Error: '{file_name}' not found.")
