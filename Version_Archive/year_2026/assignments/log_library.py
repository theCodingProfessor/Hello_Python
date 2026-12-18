"""
Module 10: Using Python Libraries: os and logging
License: MIT Clinton Garwood 2026
"""

import os
import logging


def create_app_logger():
    # The Basic Logger
    logger = logging.getLogger("mod10")
    logger.setLevel(logging.DEBUG)

    # Prevent duplicate handler creation (if function is re-used)
    if logger.handlers:
        return logger

    # File handler (logs to file)
    # APPEND
    file_handler = logging.FileHandler("mod10.log", mode="a", encoding="utf-8")
    file_handler.setLevel(logging.INFO)
    file_formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
    )
    file_handler.setFormatter(file_formatter)

    # Stream handler (prints to the console)
    stream_handler = logging.StreamHandler()
    stream_handler.setLevel(logging.DEBUG)
    stream_formatter = logging.Formatter(
        "%(levelname)s - %(message)s"
    )
    stream_handler.setFormatter(stream_formatter)

    # Add handlers to the base logger object
    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)
    logger.propagate = False

    logger.info("Logger initialized.")
    return logger


def os_navigate_features(logger):
    logger.info("Checking current working directory.")
    print(f"\nCurrent Directory: {os.getcwd()}")
    print(f"Resources Found: {os.listdir('.')}")


def os_directory_features(logger):
    # print()  → use f-strings
    # logging → use %s placeholders

    new_dir = input("\nEnter a name for the new directory: ")

    if not os.path.isdir(new_dir):
        os.mkdir(new_dir)
        logger.info('Directory "%s" created.', new_dir)

        remove = input(f'Enter "1" to keep /{new_dir}/, else press Enter to remove it: ')
        if remove != "1":
            os.rmdir(new_dir)
            logger.warning('Directory "%s" removed by user choice.', new_dir)
        else:
            logger.info('Directory "%s" kept.', new_dir)
    else:
        logger.warning('Directory "%s" already exists.', new_dir)


def os_file_features(logger):
    filename = "test_file.txt"

    if not os.path.exists(filename):
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"File {filename} created.\n")
        logger.info('File "%s" created and written.', filename)
    else:
        with open(filename, "a", encoding="utf-8") as f:
            f.write("Appending a new line.\n")
        logger.info('File "%s" appended.', filename)

    logger.info("Directory contents listed after file operation.")
    print(f"Resources in current directory: {os.listdir('.')}")


def main():
    print("\nWelcome to Module 10: Python Libraries")

    logger = create_app_logger()

    logger.debug("Program started.")
    os_navigate_features(logger)
    # os_directory_features(logger)
    os_file_features(logger)
    logger.info("Program finished.")

    return


if __name__ == '__main__':
    main()
