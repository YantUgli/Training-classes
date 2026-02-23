class User:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    def describe_user(self):
        return f'nama depan nya adalah {self.first_name}, lalu nama belakang nya {self.last_name}'

    def greet_user(self):
        return f'haiii selamat datang {self.first_name}!\n'


# user1 = User('Bryant', 'Nanur')

# user2 = User('Aisyah', 'Muhajalin')

# user3 = User('Udin', 'Perkakas')

# user1.describe_user()
# user1.greet_user()

# user2.describe_user()
# user2.greet_user()

# user3.describe_user()
# user3.greet_user()
