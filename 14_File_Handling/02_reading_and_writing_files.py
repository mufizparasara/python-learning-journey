# 1. Working with Text Files
# -> A text file stores readable characters.
# -> Examples include .txt, .csv, and .py files.
# -> Python uses text mode by default.


# 2. read() -> read() returns the file content as one string.
with open("sample.txt", "r") as file:
    content = file.read()
    print(content)


# 3. readline() -> readline() reads the next line from the file. Each call moves the file position forward.
with open("sample.txt", "r") as file:
    first_line = file.readline()
    second_line = file.readline()

    print(first_line, end="")
    print(second_line, end="")


# 4. readlines() -> readlines() returns the lines as a list of strings.
with open("sample.txt", "r") as file:
    lines = file.readlines()
    print(lines)


# 5. write()
# -> write() writes a string to a file.
# -> Mode "w" creates a file or replaces its existing content.
# -> Use \n to move to a new line.
with open("notes.txt", "w") as file:
    file.write("Python File Handling\n")
    file.write("Learning read and write operations.")


# 6. writelines() -> writelines() writes items from an iterable.
lines = ["Python\n", "Java\n", "C++\n"]

with open("languages.txt", "w") as file:
    file.writelines(lines)


# 7. Appending to a File -> Append mode "a" adds content at the end of a file.
with open("notes.txt", "a") as file:
    file.write("\nFile handling is useful.")


# 8. Important Points
# -> read(): reads the remaining file content as a string.
# -> readline(): reads one line.
# -> readlines(): returns all remaining lines in a list.
# -> write(): writes a string.
# -> writelines(): writes an iterable of strings.
# -> write mode replaces existing content.
# -> append mode preserves existing content and adds new content.
# -> Add \n yourself when you need line breaks.
