# basic loops 
# user = int (input("enter your no for iteration "))

# for i  in range(user) :
#    print(i)

# Example 1: Loop through a list 
fruits = ["apple", "banana", "orange"]

for fruit in fruits:
    print(fruit)

    # given string  
str_1 = "Tpoint Tech"  
  
# iterating over string using for loop  
for i in str_1:  
    print(i)  

# python example to iterate over sequence using index  
  
# given list  
    fruit_basket = ['apple', 'banana', 'orange', 'mango', 'kiwi']  

    for i in range(len(fruit_basket)):
        print(i , ": " , fruit_basket[i])



fruits = ['guava', 'apple', 'orange', 'mango', 'banana', 'melon']   
for i in fruits:
    print (i)
else:
    print("welcome to else block")


# while loop 

    # initializing a counter  
counter = 1  
  
# iterating using while loop  
while counter <= 5:  
  print("Tpoint Tech")  
  # incrementing counter by 1  
  counter += 1  

print ()

# nested while looop  
row = 1

while row <= 3:
    col = 1
    while col <= 4:
        print("*",end=" ")
        col +=1
    print()   # Move to the next line
    row += 1

# Nested for loop  


for i in range(1, 6):    
    for j in range(1, i + 1):    
        print(j, end=" ")    
    print()     

print()
 # Loop through numbers from 1 to 10  
for num in range(1, 11):  
    if num % 2 == 0:  
        continue  # Skip the rest of the loop for even numbers  
    print(num)      


print ()

# continue statement in python 

for char in "vivek":
    if char =='i':
     continue
    print(char , end= ''  )

print ()
print()

# Break statement 

for number in range(1, 11):
    if number == 5:
      break 
    print(number)




