class Restaurant:
    def __init__(self, name, type):
        self.restaurant_name = name
        self.cuisine_type = type
        self.number_served = 0

    def disribe_restaurant(self):
        print(f'{self.restaurant_name}, memiliki tipe {self.cuisine_type}')
    
    def open_restaurant(self):
        print(f'restaurant {self.restaurant_name} is now open!')

    def set_number_served(self, number):
        self.number_served = number

    def increment_number_served(self, number):
        self.number_served += number

    def print_served(self):
        print(f'Restaurant telah melayani : {self.number_served} pelanggan')


resto1 = Restaurant('Padang', "on demande")


resto1.print_served()

resto1.set_number_served(90)
resto1.print_served()

resto1.increment_number_served(30)
resto1.print_served()