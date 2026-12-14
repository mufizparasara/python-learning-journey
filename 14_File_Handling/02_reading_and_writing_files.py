# 1. Working with Text Files
# -> A text file stores readable characters.
# -> Examples include .txt, .csv, and .py files.
# -> Python uses text mode by default.


# 2. Reading a Complete File using read()
# -> read() returns the file content as one string.
with open("sample.txt", "r") as file:
    content = file.read()
    print(content)


# 3. Reading One Line using readline()
# -> readline() reads the next line from the file.
# -> Each call moves the file position forward.
with open("sample.txt", "r") as file:
    first_line = file.readline()
    second_line = file.readline()

    print(first_line, end="")
    print(second_line, end="")


# 4. Reading All Lines using readlines()
# -> readlines() returns the lines as a list of strings.
with open("sample.txt", "r") as file:
    lines = file.readlines()
    print(lines)


# 5. Writing to a File using write()
# -> write() writes a string to a file.
# -> Mode "w" creates a file or replaces its existing content.
# -> Use \n to move to a new line.
with open("notes.txt", "w") as file:
    file.write("Python File Handling\n")
    file.write("Learning read and write operations.")


# 6. Writing Multiple Lines using writelines()
# -> writelines() writes items from an iterable.
# -> It does not add newline characters automatically.
lines = ["Python\n", "Java\n", "C++\n"]

with open("languages.txt", "w") as file:
    file.writelines(lines)


# 7. Appending to a File
# -> Append mode "a" adds content at the end of a file.
# -> It keeps the existing content.
# -> If the file does not exist, Python creates it.
# -> Running this example adds a line to notes.txt.
with open("notes.txt", "a") as file:
    file.write("\nFile handling is useful.")


# 8. Reading and Writing with a Single File
# -> The + modes allow both reading and writing.
# -> The exact behavior depends on the selected mode.
# -> See File 3 for the complete mode comparison.


# 9. Important Points
# -> read(): reads the remaining file content as a string.
# -> readline(): reads one line.
# -> readlines(): returns all remaining lines in a list.
# -> write(): writes a string.
# -> writelines(): writes an iterable of strings.
# -> write mode replaces existing content.
# -> append mode preserves existing content and adds new content.
# -> Add \n yourself when you need line breaks.
