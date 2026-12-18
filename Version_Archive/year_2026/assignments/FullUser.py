"""
AdminUser Class
License: MIT 2026 Clinton Garwood
"""
from AdminUser import AdminUser


class FullUser(AdminUser):
    """
    Represents an administrative user with elevated privileges.
    Inherits from AdminUser.
    Attributes:
        admin_level (int)
    """

    def __init__(self, user_name, contact, new_role, new_id):
        super().__init__(user_name, contact)
        self.user_role = new_role
        self.user_id = new_id

    def set_user_role(self, new_role):
        self.user_role = new_role

    def set_user_id(self, new_id):
        self.user_id = new_id

    def get_user_role(self):
        return self.user_role

    def get_user_id(self):
        return self.user_id

    def display_data(self):
        super().display_data()
        print(f'\tUserRole: {self.user_role} \n\tUserID: {self.user_id}')
