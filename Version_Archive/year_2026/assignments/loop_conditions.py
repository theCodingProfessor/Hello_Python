"""
Challenge 5: Loops and Conditional Code
License: MIT 2026, Clinton Garwood
"""

print(f'Welcome to Challenge 5, Loops')

# Print numbers 1–10 using range()
print(f'\nPrint numbers 1–10 using range()')
for each in range(1, 11):
    print(f'\tThe count is {each}')

# Print numbers 10–1 using range() with negative steps
print(f"\nPrint numbers 10–1 using range() with negative steps")
for each in range(10, 0, -1):
    print(f'\tThe count is {each}')

# Print even numbers 10–1 using step -2
print(f'\nPrint even numbers 10–1 using step -2')
for each in range(10, 0, -2):
    print(f'\tThe count is {each}')

# Create a list of strings
# Prompt the user to enter data,
# and compare it to the list items using a for loop
print(f"\nCompare strings in a loop")
alpha_values = ["abcd", "efg", "hijk", "lmnop", "qrs", "tuv", "wxyz"]
print(f'{alpha_values}')
user_string = input("Please enter a string: ")
for index, value in enumerate(alpha_values):
    if user_string == value:
        print(f'Found {value} at location {index}')
        break
    else:
        print(f'{user_string} not found at location {index}')

# Part 2: Loop within a loop
print("\nPart 2: Loop within a loop ascending")
stop_down, stop_up = 0, 4
for outer_each in range(1, stop_up):
    for inner_each in range(1, stop_up):
        print(f'Outer Loop: {outer_each}  | Inner loop: {inner_each}')
    print()

print("\nPart 2: Loop within a loop descending")
for down_outer in range(3, stop_down, -1):
    for down_inner in range(3, stop_down, -1):
        print(f'Outer Loop: {down_outer}  | Inner loop: {down_inner}')
    print()
