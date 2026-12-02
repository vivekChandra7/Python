# concept of indexing and slicing in strings

1. # Indexing 
str1 = "Hello, World!"
print(str1[0])  # Output: H
print(str1[7])  # Output: W
print(str1[-1])  # Output: !

# types of indexing 

1. # Positive Indexing
str2 = "Python"

print(str2[0])  # Output: P
print(str2[3])  # Output: h

2. # Negative Indexing
str3 = "Programming"

print(str3[-1])  # Output: g
print(str3[-4])  # Output: m


# Slicing 
str4 = "Hello, World!"

print(str4[0:5])  # Output: Hello
print(str4[7:12])  # Output: World
print(str4[:5])   # Output: Hello
print(str4[7:])   # Output: World!


#  deliting strings 

c = "Hello, World!"
del c
print(c)  # This will raise an error because c has been deleted
del(c[0])  # This will raise an error because strings are immutable


# String operations 

# Concatenation
str5 = "Hello"

str6 = "World"
result = str5 + " " + str6
print(result)  # Output: Hello World

print("hello"== "world0")  # Output: False

# Repetition
str7 = "Hello"
print(str7 * 3)  # Output: HelloHelloHello



