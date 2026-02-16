import random

# We add a 100 numbers between -10 and 10

total = 0
for i in range(100):
    total = total + random.randint(-10, 10)
print(total)

