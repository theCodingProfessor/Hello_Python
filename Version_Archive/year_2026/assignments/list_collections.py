"""
Challenge 7: Collections as Lists
License: MIT 2026, Clinton Garwood
"""


def main():
    print(f'\nWelcome to Challenge 7; Lists and Arrays')
    integer_tuple = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

    # Binary Conversion using While loop
    binary_list = []
    count = 0
    while count < len(integer_tuple):
        binary_list.append(bin(integer_tuple[count]))
        count += 1
        # count = count + 1
    print(f'Binary list {binary_list}')

    # Octal Conversion using For Loop
    octal_list = list()
    for index, value in enumerate(integer_tuple):
        octal_list.insert(index, oct(value))
    print(f'Octal List {octal_list}')

    # Hexadecimal using List Comprehension
    hex_list = [hex(value) for value in integer_tuple]
    print(f'Hex List {hex_list}')

    # Convert Binary to Integer using While Loop
    print(f'Even values from the Binary List as integers')
    count = 0
    while count < len(binary_list):
        print(f'\t{int(binary_list[count], 2)}')
        count += 2

    # Convert Octal to Integers using for Loop
    print(f'Even values from the Octal List as integers')
    for each in octal_list:
        if int(each, 8) % 2 == 0:
            print(f'\t{int(each, 8)}')

    # Convert Hex to Integer using List Comprehension
    print(f'Even values from the Hex List as integers')
    even_hex = [int(hex_list[e_hex], 16) for e_hex in range(0, len(hex_list), 2)]
    print(even_hex)

    return


if __name__ == '__main__':
    main()
