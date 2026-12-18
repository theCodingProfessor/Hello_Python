"""
Challenge 3: Input Data and Data Types
License: MIT 2026, Clinton Garwood
"""

print(f"\nWelcome to Challenge 3, Working with Input data")

# A) Prompt user for data
user_data = input("Please enter your favorite number: ")

# B) Validate input length
if len(user_data) > 0:
    print("Data found:")
    print(f'\t{len(user_data)} characters found')
else:
    print("No data found")

# C) Examine data type as type(user_data)
print(f'The data received is of {type(user_data)}')

# D.1) Try to Cast and perform operations to float
try:
    print(f"The data as a float is {float(user_data)}")
except ValueError:
    print("Does not translate to a float")

# D.2) Try Cast and perform operations to integer
try:
    print(f"The data as an integer is {int(user_data)}")
except ValueError:
    print("Does not translate to an integer")
