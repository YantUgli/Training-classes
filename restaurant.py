class Restaurant:
    def __init__(self, name, type):
        self.restaurant_name = name
        self.cuisine_type = type

    def disribe_restaurant(self):
        return f'{self.restaurant_name}, memiliki tipe {self.cuisine_type}'
    
    def open_restaurant(self):
        return f'restaurant {self.restaurant_name} is now open!'

# resto = Restaurant('Shabuhachi', 'All you can eat')
# warteg = Restaurant('Warteg', 'on Demand')
# restoPadang = Restaurant('Rumah Makan Padang', 'on Demande')

# print(resto.disribe_restaurant())
# resto.open_restaurant()

# warteg.disribe_restaurant()
# restoPadang.disribe_restaurant()
