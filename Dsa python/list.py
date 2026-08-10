# creating a list  
#a list is a built-in data structure that allows us to store multiple items in a single variable. 

L = [20, 'TpointTech', 35.75, [20, 40, 60]]  
  
print(L)   


# creating a list  
my_lst = [25, 16.25, 'TpointTech', [20, 40, 60], 3e8]  
  
# changing the element of the list  
my_lst[1] = 'welcome'  
print(my_lst)

# Creating lists  
empty_list = []  
numbers = [11, 4, 23, 71, 58]  
mixed_list = [1, "Hello", 6.74, True]  
  
print(empty_list)  
print(numbers)  
print(mixed_list)  

print()
# creating a list  
my_lst = [7, 3, 4]  
  
# Method 1: using append()  
my_lst.append(6)  
print(my_lst)  
  
# Method 2: using insert()  
my_lst.insert(1, 13)  
print(my_lst)  
  
# Method 3: using extend()  
my_lst.extend([14, 43, 37])  
print(my_lst) 



# creating a list  
my_lst = [12, 23, 9, 17, 41]  
  
print("Iterating List using 'for' loop:")  
# Using for loop  
for ele in my_lst:  
    print(ele)  
  
print("\nIterating List using 'while' loop:")  
# Using while loop  
i = 0  
while i < len(my_lst):  
    print(my_lst[i])  
    i += 1   



