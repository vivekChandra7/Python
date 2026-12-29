# Python decorators are used to change or extend the behavior of functions without modifying their actual code. They provide reusable way to add extra functionality to existing functions.
# A decorator allows you to wrap another function and add new functionality without changing the original function permanently.
# Decorator = a function that adds extra behavior to another function, without changing it.


# Easy example of a decorator
# Here the decorator adds a "greeting" message before and after the original function runs.

def my_decorator(func):              # takes the original function as input
    def wrapper():                   # the extra behavior goes inside this inner function
        print("Hello! Welcome.")     # runs BEFORE the original function
        func()                       # call the original function
        print("Goodbye! See you.")   # runs AFTER the original function
    return wrapper                   # return the new wrapped function


@my_decorator                        # this applies my_decorator to say_name()
def say_name():
    print("My name is Vivek.")


# Now calling say_name() automatically runs the extra behavior too
say_name()

# Output:
# Hello! Welcome.
# My name is Vivek.
# Goodbye! See you.

