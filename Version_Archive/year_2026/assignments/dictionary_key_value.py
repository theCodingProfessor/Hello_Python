"""
Challenge 9: Dictionary Key Value Pairs
License: MIT 2026, Clinton Garwood
"""


def main():
    print(f'\nWelcome to Module 9: Dictionaries as Key-Value Pairs')

    # Initialize user records as tuples
    user_list = [
        ('admin', 'x2zm#S.y', 'strong'),
        ('manager', 'xr,ly.zN', 'strong'),
        ('editor', 'xrytnz', 'fair'),
        ('creator', 'xyzzts', 'fair'),
        ('guest', 'xrs', 'weak'),
        ('visitor', 'lxm', 'weak')
    ]

    # Your code will go here
    single_user = user_list[4]
    print(f'Single User {single_user}')

    # Create a dictionary from the single user list
    # sample_dictionary = {}
    # sample_dictionary = dict()
    sample_dictionary = {
        'username': single_user[0],
        'password': single_user[1],
        'strength': single_user[2],
    }

    # Print out the dictionary
    print(f'Sample Record is: {sample_dictionary}')
    print(f'\tUsername: {sample_dictionary["username"]}')
    print(f'\tPassword: {sample_dictionary["password"]}')
    print(f'\tStrength: {sample_dictionary["strength"]}')

    # user_list = [
    #     ('admin', 'x2zm#S.y', 'strong'),
    #     ('manager', 'xr,ly.zN', 'strong'),
    #     ('editor', 'xrytnz', 'fair'),
    #     ('creator', 'xyzzts', 'fair'),
    #     ('guest', 'xrs', 'weak'),
    #     ('visitor', 'lxm', 'weak')
    # ]
    # Create a Users Dictionary
    user_dictionary = dict()
    for user_tuple in user_list:
        username, passkey, security = user_tuple  # unpacking
        user_dictionary[username] = {
            'passkey': passkey,
            'security': security
        }
    print(f'Full List {user_dictionary}')
    for username, data in user_dictionary.items():
        print(f'\nUsername: {username}')
        print(f'\tPassword: {data["passkey"]}')
        print(f'\tStrength: {data["security"]}')

    # Find the users who have strong passwords
    print(f'Users with Strong Passwords')
    for username, data in user_dictionary.items():
        if data['security'] == 'strong':
            print(f'\t{username} has a strong passkey.')

    # Find the users with weak, or short passwords
    print(f'Users with Weak or Short Passwords')
    for username, data in user_dictionary.items():
        if data['security'] == 'weak' or len(data['passkey']) < 8:
            print(f'\t{username} has a weak or short passkey.')

    # Advanced Query
    security_groups = {'strong': [], 'fair': [], 'weak': []}

    for username, data in user_dictionary.items():
        security_groups[data['security']].append(username)

    print(f'\nUsers by Security Level:')
    for level, users in security_groups.items():
        print(f'\t{level.capitalize()}: {", ".join(users)}')

    return


if __name__ == '__main__':
    main()
