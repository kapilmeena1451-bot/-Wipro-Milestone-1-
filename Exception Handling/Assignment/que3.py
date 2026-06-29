# 3: Read file and print contents in title case with exception handling

try:
    file_name = input("Enter the file name: ")
    
    with open(file_name, 'r') as f:
        contents = f.read()
    
    print("\nFile contents in Title Case:")
    print(contents.title())

except FileNotFoundError:
    print(f"Error: The file '{file_name}' does not exist.")
except PermissionError:
    print(f"Error: Permission denied to read the file '{file_name}'.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")