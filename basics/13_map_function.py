# ===================================
# Map Function
# ===================================

"""
The map() function applies a given function to all
items in an input list (or any other iterable) and
returns a map object (an iterator). This is
particularly useful for transforming data in a list
comprehensively.
"""


# Normal Function
def square(x):
    return x * x


print(square(4))

# Map Function with Tuple
numbers = (1, 2, 3, 4, 5, 6, 7)
print(tuple(map(square, numbers)))

# Lambda Function with Map
print(list(map(lambda x: x * x, numbers)))

# Map Multiple Iterables
list1 = [1, 2, 3]
list2 = [4, 5, 6]

added_list = list(map(lambda x, y: x + y, list1, list2))
print(added_list)

# map() to convert a list of strings to integers
str_numbers = ["1", "2", "3", "4", "5"]
int_numbers = list(map(int, str_numbers))
print(int_numbers)

# map() to convert lowercase words to uppercase
words = ["apple", "banana", "cherry"]
upper_words = list(map(str.upper, words))
print(upper_words)


# map() with a list of dictionaries
def get_name(person):
    return person["name"]


people = [
    {"name": "sazol", "age": 20},
    {"name": "rubi", "age": 22}
]
print(list(map(get_name, people)))
