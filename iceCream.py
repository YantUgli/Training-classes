from restaurant import Restaurant

class IceCreamStand(Restaurant):
    def __init__(self, name, type, flavor):
        super().__init__(name, type)
        self.flavor = flavor

    def display_ice(self):
        print('Berikut rasa rasa eskrim yang kamu masukan: ')
        for flavor in self.flavor:
            print(flavor)

esEnak = IceCreamStand('IceCream Enak', 'kaki lima', ['stawberry', 'mango'])

esEnak.display_ice()

print(esEnak.disribe_restaurant())