import types


def add_ints(left, right):
    if int(left) == type(right) == type(int()):
        return "Integer"
    raise TypeError("Incompatible operands")


# check data types
print(f'{type(int(10))}')
add_ints(2, 2)
print(f'{add_ints(10, 20)}')