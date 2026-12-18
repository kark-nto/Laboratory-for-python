# Подготовительный эксперимент.
def changeLst(lst):
    print("ID внутри до вызова: ", id(lst))
    lst.append(4)
    print("ID внутри после вызова: ", id(lst))


def changeNum(num):
    print("ID внутри до вызова: ", id(num))
    num = 5
    print("ID внутри после вызова: ", id(num))


def changeStr(string):
    print("ID внутри до вызова: ", id(string))
    string = "new string"
    print("ID внутри после вызова: ", id(string))


myList = [1, 2, 3]
myNum = 10
myString = "old string"

print("-----------------------------------------")
print("Значение myList: ", myList, ", ID снаружи до вызова: ", id(myList))
changeLst(myList)
print("Значение myList: ", myList, ", ID снаружи после вызова: ", id(myList))
print("-----------------------------------------")
print("Значение myNum: ", myNum, ", ID снаружи до вызова: ", id(myNum))
changeNum(myNum)
print("Значение myNum: ", myNum, ", ID снаружи после вызова: ", id(myNum))
print("-----------------------------------------")
print("Значение myString: ", myString, ", ID снаружи до вызова: ", id(myString))
changeStr(myString)
print("Значение myString: ", myString, ", ID снаружи после вызова: ", id(myString))
print("-----------------------------------------")


# Практикум с 3 функциями.
def total_price(price, /, quantity=1, *, discount=0):
    return price * quantity * (1 - discount / 100)


assert total_price(100) == 100
assert total_price(100, 3) == 300
assert total_price(100, quantity=2, discount=10) == 180

# assert total_price(price=100) == 100
# assert total_price(100, 3, 0) == 300

assert abs(total_price(0.1, 3) - 0.3) < 1e-9


def sum_prices(*prices):
    return sum(prices)


assert sum_prices() == 0
assert sum_prices(25) == 25
assert sum_prices(10, 20, 5) == 35

assert sum_prices(25, 25) == 50


def product_card(name, **fields):
    return {"name": name, **fields}


assert product_card("Кабель") == {"name": "Кабель"}
assert product_card("Кабель", price=100) == {"name": "Кабель", "price": 100}
assert product_card("Мышь", price=500, wireless=True) == {
    "name": "Мышь",
    "price": 500,
    "wireless": True,
}

assert product_card(name="Монитор", price=15000, resolution="1920x1080") == {
    "name": "Монитор",
    "price": 15000,
    "resolution": "1920x1080",
}

# Задание на 2 списка.
from typing import TypedDict


class Request(TypedDict):
    title: str
    tags: set[str]


# Имя: move_requests
# Сигнатура: move_requests(source: list[Request], required_tags: set[str], destination: list[Request]) -> list[Request]
# Что получает: список заявок source, множество обязательных тегов required_tags и список destination.
# Что возвращает: список destination.
# Примеры: move_requests([{"title": "Установка", "tags": {"python", "backend"}}], {"python"}, []) Возвращает список destination, содержащий перенесённую заявку.
#          move_requests([], {"python"}, []) возвращает пустой список.
# Меняет ли переданные данные: да, удаляет подходящие заявки из source и добавляет их в destination.
# Предполагаем, что типы аргументов правильные.


def move_requests(
    source: list[Request], required_tags: set[str], destination: list[Request]
) -> list[Request]:
    if not isinstance(required_tags, set):
        raise TypeError("Тэги должны быть множеством")

    for tag in required_tags:
        if not isinstance(tag, str):
            raise TypeError("Теги должны быть строкой")

    remaining = []

    for request in source:
        if required_tags.issubset(request["tags"]):
            destination.append(request)
        else:
            remaining.append(request)
    source.clear()
    source.extend(remaining)
    return destination


# 1. Подходит одна запись
a: Request = {"title": "Python", "tags": {"slow", "base data"}}
b: Request = {"title": "C++", "tags": {"fast"}}

source: list[Request] = [a, b]
destination: list[Request] = []
required_tags = {"fast"}

result = move_requests(source, required_tags, destination)

assert source == [b]
assert destination == [a]
assert result is destination

# 2. Подходят несколько записей подряд
a = {"title": "Uragshaa", "tags": {"forward", "Buryatia"}}
b = {"title": "Shamda", "tags": {"You", "Buryatia"}}
c: Request = {"title": "durateib", "tags": {"love"}}

source = [a, b, c]
destination = []
required_tags = {"Buryatia"}

result = move_requests(source, required_tags, destination)

assert source == [c]
assert destination == [a, b]
assert result is destination

# 3. Не подходит ни одна запись
a = {"title": "Good luck", "tags": {"day"}}
b = {"title": "Good night", "tags": {"night"}}

source = [a, b]
destination = []
required_tags = {"morning"}

result = move_requests(source, required_tags, destination)

assert source == [a, b]
assert destination == []
assert result is destination

# 4. Первый список пуст
source = []
destination = []
required_tags = {"hello"}

result = move_requests(source, required_tags, destination)

assert source == []
assert destination == []
assert result is destination

# 5. Во втором списке уже есть записи
a = {"title": "Slay", "tags": {"5opka"}}
b = {"title": "King", "tags": {"42"}}

source = [b]
destination = [a]
required_tags = {"42"}

result = move_requests(source, required_tags, destination)

assert source == []
assert destination == [a, b]
assert result is destination

# 6. пустое множество тегов
a = {"title": "afro", "tags": {"black"}}
b = {"title": "mankind", "tags": {"white"}}

source = [a, b]
destination = []

result = move_requests(source, set(), destination)

assert source == []
assert destination == [a, b]
assert result is destination
