#Map function means - that the condition is applied to each and every element in the list
#it is in the format map(function,iteration)
nums = [1, 2, 3, 4]
squares = list(map(lambda x: x**2, nums))
print(squares)

#Filter function is nothing but it Selects elements based on condition
nums = [1, 2, 3, 4, 5]
even = list(filter(lambda x: x % 2 == 0, nums))
print(even)

#reduce combines all values in one value
from functools import reduce

nums = [1, 2, 3, 4]

product = reduce(lambda x, y: x * y, nums)
print(product)