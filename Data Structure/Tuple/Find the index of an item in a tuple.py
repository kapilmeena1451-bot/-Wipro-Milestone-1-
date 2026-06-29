# Program 4

t = (10, 20, 30, 40, 50)

item = int(input("Enter the item: "))

if item in t:
    print("Index of", item, "is", t.index(item))
else:
    print("Item not found.")