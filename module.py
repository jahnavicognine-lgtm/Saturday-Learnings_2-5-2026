def addition(a,b):
    return a+b
def square_list(nums):
    return [x**2 for x in nums]

def even_numbers(nums):
    return [x for x in nums if x % 2 == 0]

def square_dict(nums):
    return {x: x**2 for x in nums}