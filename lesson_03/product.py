class Product:

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def sayName(self):
        return self.name

    def sayPrice(self):
        return self.price

    def product_info(self):
        print(self.name, "стоит ", self.price, "руб.")