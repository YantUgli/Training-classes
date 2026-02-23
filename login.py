class User:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.login_attempts = 0

    def describe_user(self):
        print(f'nama depan nya adalah {self.first_name}, lalu nama belakang nya {self.last_name}')

    def greet_user(self):
        print(f'haiii selamat datang {self.first_name}!\n') 

    def increment_login_attempts(self):
        self.login_attempts += 1
        print('kamu melakukan login attempt')

    def reset_login_attempts(self):
        self.login_attempts = 0
        print('kamu melakukan reset pada login attempt')

    def print_login(self):
        print(f'kamu sudah mencoba login sebanyak {self.login_attempts}\n')


user1 = User('bryant', 'nanur')

user1.print_login()

user1.increment_login_attempts()
user1.print_login()

user1.increment_login_attempts()
user1.increment_login_attempts()
user1.print_login()

user1.reset_login_attempts()
user1.print_login()
