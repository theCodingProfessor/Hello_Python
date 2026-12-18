"""
Challenge 4: Conditional Statements
License: MIT 2026, Clinton Garwood
"""

print(f'\nWelcome to Lab 4 If, Elif, Else, AND, OR')

# A) Single and Multiple condition comparisons
year = 2026
user_string = input("Please enter a four-digit year, like 2026: ")
user_year = int(user_string)
if year == user_year:
    print(f"\tThe year is {year}, equal to {user_year}")
elif year > user_year:
    print(f"\tThe year is {year}, is greater than {user_year}")
elif year < user_year:
    print(f"\tThe year is {year}, is less than {user_year}")
else:
    print("\tYou will never reach this spot.")

# B) Compare Min and Max values
# the_min = 0
# the_max = 256
the_min, the_max = 0, 256
user_value = int(input("Please enter an integer: "))
print(f'\tThe integer you provided is {user_value}')
print(f'\tThe data type of the value is {type(user_value)}')

# C.1) Compound AND evaluations
# if the_min <= user_value and user_value <= the_max:
if the_min <= user_value <= the_max:
    print("\tThe value is within the range")

# C.2) Compound OR evaluations
if user_value < the_min or user_value > the_max:
    print("\tThe value is outside the range")
