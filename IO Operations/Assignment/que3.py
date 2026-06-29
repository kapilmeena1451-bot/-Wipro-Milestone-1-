# Accept input from user and append it to a txt file

file_name = input("Enter the file name: ")
text = input("Enter text to append: ")

try:
    with open(file_name, 'a') as f:
        f.write('\n' + text)
    print(f"Text successfully appended to '{file_name}'.")
except FileNotFoundError:
    print(f"Error: '{file_name}' not found.")
