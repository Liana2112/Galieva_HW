from address import Address
from mailing import Mailing

address_to = Address("420000", "Казань", "Пушкина", 21, 184)
adress_from = Address("400000", "Москва", "Некрасова", 15, 857)

mail = Mailing(address_to, adress_from, 1547, "TR123456789")

print(f"Отправление {mail.track} из {address_to} в {adress_from}. Стоимость {mail.cost} рублей.")

#Отправление <track> из <индекс>, <город>, <улица>, <дом> - <квартира> в <индекс>, <город>, <улица>, <дом> -<квартира>. Стоимость <стоимость> рублей.
