"""
AppUser Class
License: MIT 2026 Clinton Garwood
"""
import datetime


class AppUser:
    """
    Represents a generic application user.
    Attributes:
        user_name (str)
        contact (str)
        origin (datetime)
        last_seen (datetime)
    """

    def __init__(self, user_name, contact):
        self.user_name = user_name
        self.contact = contact
        self.origin = datetime.datetime.now()
        self.last_seen = datetime.datetime.now()

    def get_name(self):
        return self.user_name

    def get_contact(self):
        return self.contact

    def get_last_seen(self):
        return self.last_seen

    def get_origin(self):
        return self.origin

    def set_last_seen(self, last_seen):
        self.last_seen = last_seen

    def set_name(self, user_name):
        self.user_name = user_name

    def set_contact(self, contact):
        self.contact = contact

    def display_data(self):
        print(
            f"\nUser: {self.user_name} \n\tContact: {self.contact} \n\tOrigin: {self.origin} \n\tLast Seen: {self.last_seen}")
