# Множественное наследование - класс получает методы сразу нескольких родителей.
class Flying:
    def fly(self):
        print("умею летать")

class Swimming:
    def swim(self):
        print("умею плавать")

# Duck наследует от двух классов сразу: методы fly() и swim() не копируются в него,
# Python находит их в родителях при вызове.
class Duck(Flying, Swimming):
    pass


# Миксин - класс-добавка: даёт наследникам готовый метод, но сам по себе не используется.
# show_info() рассчитывает, что наследник определит get_info(): если забыть, будет AttributeError.
class InfoMixin:
    def show_info(self):
        print(self.get_info())  # self - объект наследника, поэтому вызовется его get_info()


# ObjectWithName хранит общее для разных классов поле - имя.
class ObjectWithName:
    def __init__(self, name):
        self.name = name


# Product получает name от ObjectWithName и show_info() от InfoMixin.
# Родители проверяются слева направо, поэтому миксин принято указывать первым.
# Если у Product появится свой __init__, он должен вызвать super().__init__(name).
class Product(InfoMixin, ObjectWithName):
    def get_info(self):
        return f"Товар: {self.name}"


# Room использует тот же show_info(), но сам решает, что вернёт get_info().
class Room(InfoMixin, ObjectWithName):
    def get_info(self):
        return f"Помещение: {self.name}"


# Один и тот же show_info() печатает разное: get_info() берётся из конкретного класса - это полиморфизм.
Product("куртка").show_info()
Room("аудитория 4/3").show_info()

donald = Duck()
donald.fly()  # метод унаследован от Flying
donald.swim()  # метод унаследован от Swimming
