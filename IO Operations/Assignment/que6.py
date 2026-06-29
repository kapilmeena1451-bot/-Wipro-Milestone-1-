# Count the frequency of a user entered word in a txt file

file_name = input("Enter the file name: ")
word = input("Enter the word to search: ")

try:
    with open(file_name, 'r') as f:
        content = f.read().lower()

    count = content.split().count(word.lower())
    print(f"\nThe word '{word}' appears {count} time(s) in '{file_name}'.")
except FileNotFoundError:
    print(f"Error: '{file_name}' not found.")
