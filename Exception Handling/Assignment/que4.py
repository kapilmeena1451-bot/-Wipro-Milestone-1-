# 4: List index check with exception handling

numbers = [14, -3, 27, -8, 5, -19, 33, -1, 42, -6]

print(f"List: {numbers}")

try:
    index = int(input("Enter an index (0 to 9): "))
    value = numbers[index]
    
    if value > 0:
        print(f"The number at index {index} is {value}, which is a POSITIVE number.")
    elif value < 0:
        print(f"The number at index {index} is {value}, which is a NEGATIVE number.")
    else:
        print(f"The number at index {index} is {value}, which is ZERO.")

except IndexError:
    print(f"Error: Invalid index. Please enter an index between 0 and {len(numbers)-1}.")
except ValueError:
    print("Error: Invalid input. Please enter a valid integer index.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")