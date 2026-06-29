# Program 3

my_dict = {
    "name": "Satish",
    "age": 22,
    "city": "Bhopal"
}

key = input("Enter key to search: ")

if key in my_dict:
    print("Key exists in the dictionary.")
else:
    print("Key does not exist.")