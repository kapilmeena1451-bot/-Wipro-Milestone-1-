# main.py

import mymodule

name = input("Enter a name: ")

print(mymodule.ispalindrome(name))

print("No of vowels:", mymodule.count_the_vowels(name))

freq = mymodule.frequency_of_letters(name)

print("Frequency of letters:")

for key, value in freq.items():
    print(f"{key}-{value}", end=" ")

print()