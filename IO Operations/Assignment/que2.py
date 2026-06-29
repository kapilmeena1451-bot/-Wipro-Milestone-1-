# Read first n lines from a txt file

file_name = input("Enter the file name: ")
n = int(input("Enter number of lines to read: "))

try:
    with open(file_name, 'r') as f:
        lines = f.readlines()
    print(f"\nFirst {n} lines:\n")
    for line in lines[:n]:
        print(line, end='')
except FileNotFoundError:
    print(f"Error: '{file_name}' not found.")
