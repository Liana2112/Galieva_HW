class Address:

    def __init__(self, indecs, city, street, home, kvartira):
        self.indecs = indecs
        self.city = city
        self.street = street
        self.home = home
        self.kvartira = kvartira

    def __str__(self):
        return f"{self.indecs}, {self.city}, {self.street}, {self.kvartira}"