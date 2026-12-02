# functions related to strings 

# String Length
str8 = "Hello, World!"
print(len(str8))  # Output: 13

str9 = "Python"
print(len(str9))  # Output: 6

max_length = max(len(str8), len(str9))
print(max_length)  # Output: 13



# capatalize / Title / Upper / Lower / SWAPCASE 

C = "hello"
C.capitalize()  # Output: "Hello"
print(C.capitalize())


c = "hello"
c.title()  # Output: "Hello"
print(c.title())


c = "hello"
c.upper()  # Output: "HELLO"
print(c.upper())

c = "hello"
c.lower()  # Output: "hello"
print(c.lower())

c = "Hello"
c.swapcase()  # Output: "hELLO"
print(c.swapcase())

c = "helloo world"
print(c.swapcase())  # Output: "HELLOO WORLD"

# find 

str2 = " My name is {} and I am {} years old."
print(str2.format("Alice", 25))  # Output: " My name is Alice and I am 25 years old."

# split
str3 = "apple,banana,cherry"
print(str3.split(","))  # Output: ['apple', 'banana', 'cherry']


# strip 

str4 = "          Hello, World!          "
print(str4.strip())  # Output: "Hello, World!"