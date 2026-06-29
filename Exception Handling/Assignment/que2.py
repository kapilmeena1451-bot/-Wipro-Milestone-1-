# 2: Prime number check with exception handling

try:
    num = int(input("Enter a number: "))
    
    if num < 2:
        print(f"{num} is not a prime number.")
    else:
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        
        if is_prime:
            print(f"{num} is a prime number.")
        else:
            print(f"{num} is not a prime number.")

except ValueError:
    print("Error: Invalid input. Please enter a valid integer.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")