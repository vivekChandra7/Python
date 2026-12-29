
# generators 
# generators are used to create value one at a time instead of creating all the vlauees at once.
# A Python generator is a special type of function that returns an iterator. Instead of using return, it uses the yield keyword to produce values one by one.


# examle of a generator function

# def my_generator():
#     for i in range(5):
#         yield i

# my_gen = my_generator()
# for value in my_gen:
#     print(value)  # Output: 2, 3, 4


def my_gen():
    for i in range(3):
        yield i

for v in my_gen():
    print(v)      # 0, 1, 2




    