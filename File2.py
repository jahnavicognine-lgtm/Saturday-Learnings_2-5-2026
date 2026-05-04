import module
print(module.addition(2,3))

import module

print(module.square_list([1, 2, 3]))
#Comprehensive - Means writing the code in simple and optimized way

#A Python list is an ordered, mutable collection that preserves insertion order. It can store elements of different data types and allows duplicates.

even_squares = [x**2 for x in range(10) if x % 2 == 0]
print(even_squares)

#A set is an unordered collection of unique elements. It does not maintain insertion order and does not allow duplicate values.
unique_squares = {x**2 for x in [1, 2, 2, 3]}
print(unique_squares)
#tuple
t = tuple(x**2 for x in range(5))


#A dictionary is an unordered (or insertion-ordered in Python 3.7+) collection of key-value pairs. Each key must be unique, but values can repeat.
even_square_dict = {x: x**2 for x in range(10) if x % 2 == 0}
print(even_square_dict)