
import os
from typing import List


def sample():
    file_path = './products.txt'

    if os.path.isfile(file_path):
        file = open(file=file_path, mode='r')

        content = file.read()
        print(content)
        file.close()
    else:
        file = open(file_path, 'x')
        file.write("We created a product file")
        file.close()


    with open('./products.txt', 'r') as f:
        print(f.readlines())

    with open("./products.txt", 'a') as a:
        a.write('\nNew product added!\n')

    with open(file_path, 'w') as write_oper:
        write_oper.write("Laptop - 800 Euro\n")


    lines: List[str] = [
        'Laptop - 800 Euro\n',
        'Phone - 500 Euro\n',
        'Tablet - 300 Euro\n'
    ]

    with open("new_products.txt", 'w+') as new:
        content = open("./products.txt", 'r').readlines()
        for line in content:
            lines.append(line)
        new.writelines(lines)


def seek_for_line(char_index, fp) -> None:
    with open(fp, 'r') as file_r:
        file_r.seek(char_index)
        print(file_r.readlines())


def write_binary(data) -> None:
    with open("products.bin", "wb+") as bin_file:
        bin_file.write(data)


def read_binary() -> None:
    with open("products.bin", "rb") as bin_file:
        print(bin_file.read())


def string_operations1():
    # replace, split, strip
    with open("new_products.txt", "r+") as string:
        content = string.read()
        content = content.replace('Euro', 'EUR')
        content = content.replace('\n', '')
        print(content)


def string_operations2():
    s = "  Laptop"
    print(len(s))
    print(len(s.strip()))

    with open("new_products.txt", 'r+') as string:
        content = string.read()
        content = content.split()
        for word in content:
            print(word)


def main() -> None:
    # seek_for_line(25, './products.txt')

    # binary_data = b'This is product information'
    # write_binary(binary_data)
    # read_binary()

    string_operations2()
    string_operations2()


if __name__ == "__main__":
    main()
