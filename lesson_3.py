# Инкапсуляция - сокрытие
# Данные объекта прячут внутри класса, а менять их разрешают только через
# методы с проверками - снаружи нельзя записать в атрибут что угодно

class BankAccount:
    def __init__(self, name, balance, secret_code):
        # одно подчёркивание - protected: договорённость "не трогай снаружи",
        # Python доступ технически не запрещает
        self._name = name
        # два подчёркивания - private: Python искажает имя (name mangling),
        # и снаружи атрибут виден только как _BankAccount__balance
        self.__balance = balance
        self.__secret_code = None
        # код проверяет тот же сеттер, что и при обычной смене:
        # нельзя создать объект сразу с недопустимым значением,
        # и правило проверки записано в одном месте
        self.set_secret_code(secret_code)

    # геттер для баланса
    # сеттера у баланса нет: геттер значение только читает,
    # а изменить баланс снаружи класс не даёт
    def get_balance(self):
        print(self.__balance)
        return self.__balance

    # геттер секретного кода
    def get_secret_code(self):
        return self.__secret_code

    # сеттер
    # геттер и сеттер - обычные методы; сеттер получает новое значение,
    # проверяет его и только потом записывает в приватный атрибут
    def set_secret_code(self, new_secret_code):
        # raise выбрасывает исключение: выполнение метода прерывается,
        # а ошибку получает вызывающий код (её можно поймать через try/except).
        # print в отличие от этого просто печатает текст и ничего не защищает
        if len(new_secret_code) < 6:
            # print("Новый секретный код слишком короткий")
            raise ValueError("Новый секретный код слишком короткий. Минимум 6 символов")
        self.__secret_code = new_secret_code

    # @property превращает метод в свойство: его читают без скобок,
    # как обычный атрибут - igor_account.secret_code
    @property
    def secret_code(self):
        return self.__secret_code

    # @secret_code.setter перехватывает присваивание igor_account.secret_code = ...
    # имя свойства должно совпадать с объявленным выше в @property
    @secret_code.setter
    def secret_code(self, new_secret_code):
        print(f"внутри сеттера {new_secret_code}")
        if len(new_secret_code) < 6:
            # print("Новый секретный код слишком короткий")
            raise ValueError("Новый секретный код слишком короткий. Минимум 6 символов")
        self.__secret_code = new_secret_code

# PEP8 - свод правил оформления кода Python: пробелы, имена, длина строк
# Он делает код легче читать, но на работу программы не влияет
igor_account = BankAccount("Igor", 10_000, "abcdef")
# к protected атрибуту доступ есть, но так нарушают договорённость
print(igor_account._name)
# igor_account.__balance = -1_000
# name mangling - искажение имени: внутри класса self.__balance превращается
# в _BankAccount__balance, а снаружи такого превращения нет. Поэтому строка
# выше создала бы новый атрибут __balance, а настоящий баланс остался бы 10_000
igor_account._name = "Almaz"
print(igor_account.__dict__)
# __dict__ - все атрибуты объекта с их настоящими именами:
# видно, что __balance хранится как _BankAccount__balance
# print(igor_account._name, igor_account.__balance)
print(igor_account.get_balance())
print(igor_account.get_secret_code())
igor_account.set_secret_code("qwerty")
print(igor_account.get_secret_code())
# чтение свойства: геттер вызывается сам, скобки не нужны
print(igor_account.secret_code)
# присваивание идёт через @secret_code.setter; код короче 6 символов,
# поэтому раскомментированная строка ниже выбросила бы ValueError
# igor_account.secret_code = "qwe"
igor_account.secret_code = "qwerty1111"
# код "qwerty" проходит проверку, поэтому последний print выполнится
print(igor_account.secret_code)
print(igor_account.get_secret_code())