from smartphone import Smartphone

catalog = [
    Smartphone("Samsung", "S21", "+79123456789"),
    Smartphone("Samsung", "S22", "+79111111111"),
    Smartphone("Samsung", "S23", "+79122222222"),
    Smartphone("Samsung", "S24", "+79133333333"),
    Smartphone("Samsung", "S25", "+79144444444"),
]

for smartphone in catalog:
    print(smartphone.marka, smartphone.model, smartphone.number)
#<марка> - <модель>. <номер телефона>
