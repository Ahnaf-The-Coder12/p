file_name = "Sample_File (1).txt"

# 1. Open the file and print the contents of the file
file = open(file_name, "r")
print(file.read())
file.close()

print("-" * 40)

# 2. Print the first ten characters of the file
file = open(file_name, "r")
print(file.read(10))
file.close()

print("-" * 40)

# 3. Print the first line of the file
file = open(file_name, "r")
print(file.readline().strip())
file.close()

print("-" * 40)

# 4. Print the first four lines of the file
file = open(file_name, "r")
for i in range(4):
    line = file.readline()
    if line:
        print(line.strip())
file.close()

print("-" * 40)

# 5. Loop through the contents of the file and print all the lines one by one
file = open(file_name, "r")
for line in file:
    print(line.strip())
file.close()