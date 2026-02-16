a = [1, 2, 3]
a.append("John")
a.append("Doe")
print(a)

string = "Hello World"
string = string.upper()

a = [1, 2, 3]
a.append(4)
print(a)

# extend is same as +
a1 = [1, 2, 3]
a2 = [4, 5, 6]
a1.extend(a2)
print(a1)

a2.extend(a1)
print(a2)
a2.sort(reverse=True)
print(a2)
