# Writing to a text file
with open("sample.txt", "w") as f:
    f.write("Hello, World!\n")
    f.write("Python File Handling")

# Reading from a text file
with open("sample.txt", "r") as f:
    content = f.read()
    print(content)