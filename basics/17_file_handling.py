
# ============================================
# Python File Handling
# ============================================


# 1. Create and write a file
with open("example.txt", "w", encoding="utf-8") as file:
    file.write("Hi I'm Sazol\n")
    file.write("I'm learning Python")


# 2. Read the entire file
with open("example.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)


# 3. Read line by line
with open("example.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.rstrip("\n"))


# 4. Overwrite existing content
with open("example.txt", "w", encoding="utf-8") as file:
    file.write("Hello World!\n")
    file.write("New Line.\n")


# 5. Append content
with open("example.txt", "a", encoding="utf-8") as file:
    file.write("New content added.\n")


# 6. Write multiple lines
lines = [
    "First line\n",
    "Second line\n",
    "Third line\n"
]

with open("example.txt", "a", encoding="utf-8") as file:
    file.writelines(lines)


# 7. Read final content
with open("example.txt", "r", encoding="utf-8") as file:
    print(file.read())


# 8. Binary file handling
data = bytes([0, 1, 2, 3, 4])

with open("example.bin", "wb") as file:
    file.write(data)

with open("example.bin", "rb") as file:
    content = file.read()
    print(content)
  
