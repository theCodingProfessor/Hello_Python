"""
Clinton Garwood
Challenge 10: Try Catch and Libraries
"""
import os


def os_file_handling(name_string):
    print("Now inside os_file_handling function.")
    print(f'The current directory is: {os.getcwd()}')
    try:
        if os.path.exists(name_string):
            with open(name_string, 'a') as os_app:
                os_app.write(f"Add this line too\n")
        else:
            with open(name_string, 'w') as os_wri:
                os_wri.write(f"Creating the file\n")
    except FileNotFoundError as fnfe:
        print(f'Error is {fnfe}')
    except OSError as ose:
        print(f'Error is {ose}')
    except PermissionError as pe:
        print(f'Error is {pe}')
    except TypeError as te:
        print(f'Error is {te}')
    except Exception as ex:
        print(f'Error is {ex}')


def path_file_handling(name_string):
    from pathlib import Path
    file_path = Path(name_string)
    try:
        if file_path.exists():
            with open(file_path, 'a') as write_file:
                write_file.write("add a new line\n")
        else:
            with open(file_path, 'w') as write_fl:
                write_fl.write("Creating a new file\n")
    except FileNotFoundError as fnfe:
        print(f"The error is {fnfe}")
    except Exception as expt:
        print(f'The error is {expt}')


def try_catch(name_string):
    """
    Handle exceptions using Python try-except block.
    The best practice is to catch specific exceptions rather
    than using a broad OSError (both methods shown below).
    :param name_string:
    :return:
    """
    print(f"\nInside the try_catch function.")
    print(f'\tThe current directory is {os.getcwd()}')
    try:
        with open(name_string, 'r') as file_handle:
            print(f'{file_handle.read()}')
    except OSError as ose:
        print(f'The error is {ose}')
    # Try Directory Navigation
    try:
        os.chdir(name_string)
        print(f'\tThe current directory is {os.getcwd()}')
    except OSError as ose:
        print(f'The error is {ose}')
    except FileNotFoundError as fnfe:
        print(f'The error is {fnfe}')
    except PermissionError as pe:
        print(f'The error is {pe}')
    except NotADirectoryError as nade:
        print(f'The error is {nade}')
    # Industry Bounty
    # Cash reward if you can break a commercial piece of software

    # File Handling Modes:
    # 'r' = read
    # 'w' = write
    # 'x' = create
    # 'a' = append


def main():
    # Try Catch for File handling
    print(f"\nWelcome to Challenge 11: Exception Handling")

    # Review the scope of imports and logger initialization
    name_string = input(f'\tProvide a name for a file or directory: ')

    # Create and Remove Resources (Files)
    os_file_handling(name_string)

    # Create and Remove Resources (Directories)
    path_file_handling(name_string)

    # Introduce Try-Catch Feature
    try_catch(name_string)


if __name__ == "__main__":
    main()
