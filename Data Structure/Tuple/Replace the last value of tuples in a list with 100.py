# Program 5

sample_list = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]

new_list = []

for item in sample_list:
    new_tuple = item[:-1] + (100,)
    new_list.append(new_tuple)

print("Original List:", sample_list)
print("Updated List:", new_list)