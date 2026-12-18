"""
UserData Class
Properties
Methods
License: MIT 2026 Clinton Garwood
"""


class UserData:
    user_name = "unknown"
    user_role = "guest"
    user_id = "-1"

    def __init__(self, new_name, new_role, new_id):
        # Constructor
        self.set_user_name(new_name)
        self.set_user_role(new_role)
        self.set_user_id(new_id)
        print("UserData Object is Created.")

    # Create Getters and Setters: Methods of the Object
    def get_user_name(self):
        return self.user_name

    def set_user_name(self, name):
        self.user_name = name

    def get_user_role(self):
        return self.user_role

    def set_user_role(self, role):
        self.user_role = role

    def get_user_id(self):
        return self.user_id

    def set_user_id(self, new_id):
        self.user_id = new_id

    def to_string(self):
        return (f"\nUserData Object:"
                f"\n\t{self.user_name},"
                f"\n\tRole: {self.user_role},"
                f"\n\tID: {self.user_id}")


def main():
    print(f'\nWelcome to Challenge 12 OOP')

    # Default Object
    my_object = UserData('Kong', 'Builder', 2)
    print(f'{my_object.to_string()}')

    # Updated Object
    my_object.set_user_name("Quincy")
    my_object.set_user_id(20)
    my_object.set_user_role("Editor")
    print(f'{my_object.to_string()}')


if __name__ == "__main__":
    main()
