
print("Welcome to the mini-calculator")

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Can't divide by zero"
    return x / y

operations = {
    '+': add,
    '-': subtract,
    '*': multiply,
    '/': divide
}

while True:
    op = input("Enter operation (+, -, *, /) or 'q' to quit: ")
    if op.lower() == 'q':
        print("Goodbye!")
        break
    if op in operations:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        result = operations[op](a, b)
        print("Result:", result)
    else:
        print("Invalid operation")


for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

import random   

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
  
secret_number = random.randint(1, 100)
attempts = 0
guess = None

   
while guess != secret_number:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
                print("Too low! Try again.")
        elif guess > secret_number:
                print("Too high! Try again.")
        else:
            print(f"Congratulations! You guessed it in {attempts} attempts.")
    except ValueError:
        print("Please enter a valid number.")