class Phone:
    def __init__(self):
        self.contacts = {}

    def add_contact(self, name, number):
        self.contacts[name] = number
        print(f"Contact '{name}' added.")

    def remove_contact(self, name):
        if name in self.contacts:
            del self.contacts[name]
            print(f"Contact '{name}' removed.")
        else:
            print(f"Contact '{name}' not found.")

    def make_call(self, name):
        if name in self.contacts:
            print(f"Calling {name} ({self.contacts[name]})...")
        else:
            print(f"{name} is not in your contacts.")


class Camera:
    def take_pic(self):
        print("The picture was taken successfully.")


class Smartphone(Phone, Camera):
    def __init__(self):
        super().__init__()  # Initialize Phone's attributes


# Example usage
my_phone = Smartphone()

# Phone features
my_phone.add_contact("Ahmed", "123456789")
my_phone.add_contact("Badr", "987654321")
my_phone.make_call("Ahmed")
my_phone.remove_contact("Badr")
my_phone.make_call("Badr")

# Camera feature
my_phone.take_pic()
