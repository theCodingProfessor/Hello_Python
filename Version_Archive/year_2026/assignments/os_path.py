"""
Module 11: Exceptions and Errors
License: MIT Alexandra Alamos 2026
"""
import os
import logging


def use_logger():
    logging.basicConfig(
        filename="mod11.log",
        filemode="a",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    logger = logging.getLogger("mod11")
    logger.setLevel(logging.DEBUG)

    logger.debug("Program Startup: debug test")
    logger.info("Program Startup: info test")
    logger.warning("Program Startup: warning test")
    logger.error("Program Startup: error test")
    logger.critical("Program Startup: critical test")
    return logger


def os_file_handling(file_name, logger):
    print(f"\nInside os_file_handling: \n\tCurrent Directory: {os.getcwd()}")
    if os.path.exists(file_name):
        with open(file_name, "a") as file:
            file.write("Append using os module\n")
        logger.info("Appended to existing file: %s", file_name)
    else:
        with open(file_name, "w") as file:
            file.write(f"Created {file_name} using os_file_handle()\n")
        logger.info("Created file: %s", file_name)
        # FileNotFoundError
    return


def try_catch_file(file_name, logger):
    # Gracefully Handle File Read/Write Errors
    print(f"\nInside try_catch: \n\tCurrent Dir: {os.getcwd()}")
    try:
        with open(file_name, "r") as file:
            print(f'\nFile name: "{file_name}" \nFile Contents:\n{file.read()}')
        logger.info("Successfully read file: %s", file_name)
    except FileNotFoundError as error:
        print(f'\tFile "{file_name}" does not exist.')
        logger.warning("Warning: %s does not exist. %s", file_name, error)
    except OSError as error:
        print(f"\tError reading file: {error}")
        logger.error("OSError while reading %s: %s", file_name, error)


def create_directory(dir_name):
    logger = logging.getLogger("mod11")

    if os.path.exists(dir_name):
        if os.path.isdir(dir_name):
            print(f'\tDirectory "{dir_name}" already exists.')
            logger.warning('Warning: directory "%s" already exists.', dir_name)
        else:
            print(f'\tA file named "{dir_name}" already exists. Cannot create directory.')
            logger.error(
                'Error: file "%s" already exists, so directory cannot be created.',
                dir_name,
            )
        return
    try:
        os.mkdir(dir_name)
        print(f'\tDirectory "{dir_name}" created.')
        logger.info('Success: directory "%s" created.', dir_name)
    except PermissionError as error:
        print(f'\tInsufficient permissions to create "{dir_name}".')
        logger.error('Error: permission denied creating "%s". %s', dir_name, error)
    except OSError as error:
        print(f'\tCould not create directory "{dir_name}".')
        logger.error('Error: failed to create directory "%s". %s', dir_name, error)


def try_catch_directory(dir_name):
    logger = logging.getLogger("mod11")

    if not os.path.exists(dir_name):
        print(f'\tDirectory "{dir_name}" does not exist.')
        logger.warning('Warning: path "%s" does not exist.', dir_name)
        return

    if not os.path.isdir(dir_name):
        print(f'\t"{dir_name}" exists, but it is not a directory.')
        logger.error('Error: path "%s" is not a directory.', dir_name)
        return
    try:
        os.chdir(dir_name)
        print(f'\tSuccessfully navigated to {dir_name}')
        logger.info('Success: changed directory to "%s".', dir_name)
    except PermissionError as error:
        print(f'\tInsufficient permissions for "{dir_name}".')
        logger.error('Error: permission denied for "%s". %s', dir_name, error)
    except OSError as error:
        print(f'\tCould not navigate to "{dir_name}".')
        logger.error('Error: failed to change directory to "%s". %s', dir_name, error)


def main():
    print("\nWelcome to Module 11: Error Handling and Exceptions.")

    logger = use_logger()
    logger.debug("Program started.")

    # Traditional File Handling Routines
    create_file = input('\nEnter a working filename to create or append to: ')
    os_file_handling(create_file, logger)
    # Safe File Handling Try-Catch Routines
    read_file = input('\nEnter a filename to test reading: ')
    try_catch_file(read_file, logger)

    # Traditional Directory Routines
    create_dir = input("\nEnter a directory name to create: ")
    create_directory(create_dir)

    # Safe Directory Try-Catch Routines
    test_dir = input("\nEnter a directory name to test navigation: ")
    try_catch_directory(test_dir)

    logger.info("Program finished.")
    return


if __name__ == "__main__":
    main()
