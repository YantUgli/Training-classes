import users

class Admin(users.User):
    def __init__(self, first_name, last_name, privilages):
        super().__init__(first_name, last_name)
        self.privilages = privilages

class Privilages(Admin):
    def __init__(self, first_name, last_name, privilages):
        super().__init__(first_name, last_name, privilages)

    def show_privilages(self):
        print(f'ini adalah privilages yang dimiliki {self.first_name}')
        for privilage in self.privilages:
            print(privilage)

admin1 = Admin('admin', '', ['can add post', 'can delete post'])

admin1.describe_user()

admin2 = Privilages('admin2', '', ['can add post', 'can delete all post'])

admin2.show_privilages()