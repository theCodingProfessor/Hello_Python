"""
Challenge 8: Matrix Tables
License: MIT 2026, Clinton Garwood
"""


def main():
    print(f'\nWelcome to Challenge 8; Matrix Tables')

    # Row tuples
    r1 = ('X', 'R', 'S')
    r2 = ('L', 'Y', 'T')
    r3 = ('M', 'N', 'Z')

    # Column tuples
    c1 = ('X', 'L', 'M')
    c2 = ('R', 'Y', 'N')
    c3 = ('S', 'T', 'Z')

    # Print Matrix by Row
    print(f'\nNow printing: Matrix by Rows')
    print(f'\t{r1}')
    print(f'\t{r2}')
    print(f'\t{r3}')

    # Print Matrix by Row
    print(f'\nNow printing: Matrix by Rows with Index')
    print(f'\t{r1[0]} | {r1[1]} | {r1[2]}')
    print(f'\t{r2[0]} | {r2[1]} | {r2[2]}')
    print(f'\t{r3[0]} | {r3[1]} | {r3[2]}')

    # Row Matrix: List of Lists
    row_matrix = [r1, r2, r3]
    print(f'\nNow printing: Row Matrix {row_matrix}')

    # Row Matrix: List of Lists
    print(f'\nNow printing: Row Matrix with Index')
    print(f'\t{row_matrix[0][0]} | {row_matrix[0][1]} | {row_matrix[0][2]}')
    print(f'\t{row_matrix[1][0]} | {row_matrix[1][1]} | {row_matrix[1][2]}')
    print(f'\t{row_matrix[2][0]} | {row_matrix[2][1]} | {row_matrix[2][2]}')

    # Row Matrix: Loop on List of Lists
    print(f'\nNow printing: Row Matrix with Loop')
    for each, value in enumerate(row_matrix):
        print(f'\t{value[0]} | {value[1]} | {value[2]}')

    # Print Raw Column Data
    print(f'\nNow printing: Raw Column Data')
    print(f'\t{c1}')
    print(f'\t{c2}')
    print(f'\t{c3}')

    # Print Column Data with Index
    print(f'\nNow printing: Column Data with Index')
    print(f'\t{c1[0]} | {c2[0]} | {c3[0]}')
    print(f'\t{c1[1]} | {c2[1]} | {c3[1]}')
    print(f'\t{c1[2]} | {c2[2]} | {c3[2]}')

    # Column Matrix: Loop on List of Lists
    column_matrix = [c1, c2, c3]
    print(f'\nNow printing: Column Matrix with Loop')
    for each in range(0, 3):
        print(f'\t{column_matrix[0][each]} | {column_matrix[1][each]} | {column_matrix[2][each]}')

    # Column Matrix: Loop on List of Lists
    print(f'\nTable Representation: col_matrix, loop, and zip(*)')
    for row in zip(*column_matrix):
        print(f'\t{row[0]} | {row[1]} | {row[2]}')

    return


if __name__ == '__main__':
    main()
