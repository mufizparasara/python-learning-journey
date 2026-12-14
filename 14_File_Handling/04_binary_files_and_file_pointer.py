# 1. Working with Binary Files
# -> Binary files store data as bytes rather than readable text.
# -> Examples include images, audio, video, and PDF files.
# -> Binary data is commonly handled using bytes.


# 2. Text Files vs Binary Files
# -> Text mode reads and writes strings.
# -> Binary mode reads and writes bytes.
# -> Use "t" for text mode (the default).
# -> Use "b" for binary mode.


# 3. Reading a Binary File ("rb")
# -> rb opens an existing file for reading bytes.
# -> The file must exist.

with open("image.jpg", "rb") as file:
    data = file.read()
    print(type(data))
# Output:
# <class 'bytes'>
# -> This example requires image.jpg to exist.


# 4. Writing a Binary File ("wb")
# -> wb creates a binary file or replaces its existing content.
# -> Binary write operations expect bytes.
data = bytes([65, 66, 67])

with open("data.bin", "wb") as file:
    file.write(data)



# 5. Appending to a Binary File ("ab")
# -> ab adds bytes at the end of a binary file.
# -> It creates the file if it does not exist.
with open("data.bin", "ab") as file:
    file.write(bytes([68, 69]))


# 6. Copying a Binary File
# -> Read the source in binary mode and write the bytes to another file.
# -> Reading in chunks is useful for large files.
# -> It copies the file in chunks of up to 1024 bytes.
# -> This example requires source.jpg to exist.

with open("source.jpg", "rb") as source:
    with open("copy.jpg", "wb") as destination:
        while True:
            chunk = source.read(1024)

            if not chunk:
                break

            destination.write(chunk)


# 7. File Pointer
# -> A file pointer represents the current position in an opened file.
# -> Reading and writing move the file pointer.


# 8. tell() Method
# -> tell() returns the current position of the file pointer.

with open("sample.txt", "rb") as file:
    print(file.tell())
    file.read(5)
    print(file.tell())
# Output:
# 0
# 5
# -> This example requires sample.txt to exist.


# 9. seek() Method
# -> seek() moves the file pointer to a specified position.
# -> seek(offset, whence) uses:
#    0 = beginning of file (default)
#    1 = current position
#    2 = end of file
# -> In binary mode, offsets are measured in bytes.

with open("data.bin", "rb") as file:
    file.seek(2)
    print(file.read(1))
# Output:
# b'C'


# 10. Important Points
# -> Binary mode uses bytes, not strings.
# -> rb: read binary data.
# -> wb: write binary data; replaces existing content.
# -> ab: append binary data.
# -> tell(): returns the current file position.
# -> seek(): changes the file position.
# -> Use binary mode for images and other non-text files.
