"""
Challenge 6: User Defined Functions
License: MIT 2026, Clinton Garwood
Filename: def_functions.py
"""


def just_print():
    print(f'\n\tInside the just_print function.')
    return


def add_and_return(number_in):
    return number_in + number_in


def empty_or_not(string_in):
    """
    Checks if a string is empty or not.
    Returns 1 if the string has data, 0 if empty.
    """
    status = 0
    if len(string_in) > 0:
        status = 1
    return status


def main():
    print(f'\n Welcome to Challenge 6: Defining Functions')

    # Call User Defined Functions
    just_print()
    print(add_and_return(10))
    print(empty_or_not("all good"))

    return


if __name__ == "__main__":
    main()
