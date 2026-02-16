# we will open the file, and read from it

try:
    fd = open("text.txt") # file descriptor
    print("File opened")
    # we can use the read method
    print(fd.read())
    print("File read")
    fd.close() # shows that we are done

except FileNotFoundError:
    print("Sorry, file not found")

# another simpler way (more pythonic)
with open("text.txt", "r") as fd: # "r" means it is for reading
    print(fd.read())

# smarter way to read, line by line (less likely to crash with large docs)
with open("text.txt", "r") as fd:
    for line in fd:
        print(line)
# here, it adds lines (spaces/empty lines)
        print(line, end="")
# you  can also do print(line.strip())

