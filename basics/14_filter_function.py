# ==============================================
# Filter Function
# ==============================================

"""
The filter() function constructs an iterator from
elements of an iterable for which a function returns
true. It is used to filter out items from a list
(or any other iterable) based on a condition.
"""


# Normal function
def even(num):
    return num % 2 == 0


print(even(20))

# Filter function using list for even numbers
lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
print(list(filter(even, lst)))

# Filter with a lambda function
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
greater_than_five = list(filter(lambda x: x > 5, numbers))
print(greater_than_five)

# Filter with a lambda function and multiple conditions
even_and_greater_than_five = list(
    filter(lambda x: x > 5 and x % 2 == 0, numbers)
)
print(even_and_greater_than_five)

# filter() to check if age is greater than 15 in dictionaries
people = [
    {"name": "sazol", "age": 20},
    {"name": "rana", "age": 18},
    {"name": "jhon", "age": 14}
]


def age_greater_than_15(person):
    return person["age"] > 15


print(list(filter(age_greater_than_15, people)))
