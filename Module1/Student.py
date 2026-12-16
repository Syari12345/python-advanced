
import os
from typing import List


def student_file():

    file_path = "./students.txt"

    # Check if the file exists
    if os.path.isfile(file_path):
        with open(file_path, "r") as file:
            content = file.read()
            print("Students in file:")
            print(content)

    else:
        with open(file_path, "x") as file:
            file.write("John - 20\n")
            file.write("Anna - 22\n")
            file.write("Mark - 21\n")

    # Read all lines
    with open(file_path, "r") as file:
        print(file.readlines())

    # Append new student
    with open(file_path, "a") as file:
        file.write("David - 23\n")

    # Read again
    with open(file_path, "r") as file:
        print("After adding a student:")
        print(file.read())

    # Write new content
    lines: List[str] = [
        "Student List\n",
        "John - 20\n",
        "Anna - 22\n",
        "Mark - 21\n"
    ]

    with open("new_students.txt", "w+") as file:
        file.writelines(lines)


def find_student(char_index, fp):

    with open(fp, "r") as file:
        file.seek(char_index)
        print(file.readlines())


def write_binary(data):

    with open("students.bin", "wb+") as file:
        file.write(data)


def read_binary():

    with open("students.bin", "rb") as file:
        print(file.read())


def string_operations():

    with open("new_students.txt", "r+") as file:

        content = file.read()

        # Replace
        content = content.replace("Student", "University")

        # Remove spaces and split
        content = content.strip()
        content = content.split()

        for word in content:
            print(word)


def main():

    student_file()

    find_student(0, "students.txt")

    binary_data = b"Student information"
    write_binary(binary_data)
    read_binary()

    string_operations()


if __name__ == "__main__":
    main()
