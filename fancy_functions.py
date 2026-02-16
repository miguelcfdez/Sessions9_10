def add_numbers(a, b, c=0):
    return a + b + c

print(add_numbers(1, 2))
print(add_numbers(5, 8, 9)) # call by position!!

# Our function returns but WE print

print(add_numbers(b = 7, c = 11, a = -100)) # call by name !!

# A function that calls itself is called recursive function
# factorial of n = n X factorial of n-1
def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n-1)

print(factorial(5))
print(factorial(10))

# functions can call other function
# the name is bond, james bond
def greeting(name):
    return f"The name is: {name}"
print(greeting("Casas, Miguel Casas"))

def bond_name(first, last):
    return f"{last}, {first} {last}"

print(greeting(bond_name("Jerry", "Bond")))

def greeting(name):
    message = f"The name is: {name}\n"
    message += f"Je m'appelle: Le{name}"
    return message

