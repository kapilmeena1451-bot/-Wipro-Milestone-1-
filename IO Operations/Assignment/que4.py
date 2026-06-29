# Read file line by line and store each line into a list

file_name = input("Enter the file name: ")

try:
    with open(file_name, 'r') as f:
        lines = [line.strip() for line in f.readlines()]

    print("\nLines stored in list:\n")
    for i, line in enumerate(lines):
        print(f"[{i}] {line}")
except FileNotFoundError:
    print(f"Error: '{file_name}' not found.")
