# 1. Create a text file
file = open("loops.txt","w")
file.write("Hello Python")
file.close()

# 2. Write multiple lines to the file
file = open("loops.txt","w")
file.write("Python\n")
file.write("Java\n")
file.write("C++\n")
file.close()

# 3. Read a complete file
file = open("loops.txt","r")
data = file.read()
print(data)
file.close()

# 4. Read the first line of a file
file = open("loops.txt","r")
data = file.readline()
print(data)
file.close()

# 5. Read all lines into a list
file = open("loops.txt","r")
data = file.readlines()
print(data)
file.close()

# 6. Append data to an existing file
file = open("loops.txt","a")
data = file.write("C Programming\n")
print(data)
file.close()

