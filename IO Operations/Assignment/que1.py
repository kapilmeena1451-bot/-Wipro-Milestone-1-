# Read entire content from a txt file and display it

file_name = input("Enter the file name: ")

try:
    with open(file_name, 'r') as f:
        content = f.read()
    print("\nFile Content:\n")
    print(content)
except FileNotFoundError:
    print(f"Error: '{file_name}' not found.")
