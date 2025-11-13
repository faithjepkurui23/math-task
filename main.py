from math_utils import factorial, is_prime, fibonacci
print ("CHOOSE A MATHEMATHICAL EXPRESSION:") 
print("1. Factorial")
print("2.Prime check") 
print("3. Fibonacci sequence")

choice = input("Enter your choice (1,2,3): ")

if choice == "1":
    n= int(input("Enter a number to find its factorial: "))
    print(f"The factorial of {n} is {factorial(n)}")

elif choice== "2":
    n =int(input("Enter a number to check if it is a prime number:"))
    if is_prime(n):
        print(f"{n} is a prime number.")
    else:
        print(f"{n} is not a prime number.")

elif choice == "3":
    n=int(input("How many Fibonacci numbers do you want?: "))
    print(f"The first {n} Fibonacci numbers are : {fibonacci(n)}")

else: 
    print("Invalid choice! Please run the program again and choose 1,2,3")
