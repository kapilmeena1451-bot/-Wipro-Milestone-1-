# Project 1: Dictionary of People and Interesting Facts

# Create a dictionary
people = {
    "Jeff": "Is afraid of Dogs.",
    "David": "Plays the piano.",
    "Jason": "Can fly an airplane."
}

# Display original dictionary
print("Original List:\n")

for person, fact in people.items():
    print(person + ": " + fact)


people["Jeff"] = "Is afraid of heights."


people["Jill"] = "Can hula dance."


print("\nUpdated List:\n")

for person, fact in people.items():
    print(person + ": " + fact)