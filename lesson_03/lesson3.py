from lesson_03.users import Users #читается: из файла user импортируй сущность User
from card import Card #читается: из файла card импортируй сущность Card

alex = Users("Alex")
#mark = Users("Mark")
#marta = Users("Marta")

alex.sayName()
alex.sayAge() #в скрипте уже был запрос на выведение возраста
alex.setAge(33) #создали запрос на изменение возраста
alex.sayAge() #создали запрос на проверку изменения возраста

card = Card("1234 5678 8765 4321", "03/28", "Alex F") #карточка с параметрами
#card.pay(1000) #из карточки вызвали метод и указали сумму

alex.addCard(card) #добавили карточку
alex.getCard().pay(1000) #пользователь оплачивает карточкой из своего класса