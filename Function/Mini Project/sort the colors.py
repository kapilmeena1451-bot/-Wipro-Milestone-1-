# Project 1: Sort Hyphen-Separated Colors

def sort_colors(color_string):
    # Split the string into a list
    colors = color_string.split("-")

    # Sort the list alphabetically
    colors.sort()

    # Join the sorted list with hyphens
    return "-".join(colors)


# Take input from the user
color_input = input("Enter hyphen-separated colors: ")

# Display the sorted colors
print("Sorted colors:", sort_colors(color_input))