

# How to catch multiple exceptions in python
# Multiple exception handling is a way to handle different types of errors in a program using multiple except blocks


try:
    num = int(input("Enter a number: "))
    result = 10 / num
except ValueError:
    print("Invalid input. Please enter a valid number.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
except Exception as e:
    print("An unexpected error occurred:", str(e))
finally:
    print("Execution completed.")
    print("Result:", result)

    