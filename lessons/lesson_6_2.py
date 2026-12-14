# super() - это не "прямой родитель", а следующий класс в цепочке поиска методов (MRO).
class Animal:
    def move(self):
        print("животное двигается")  # конец цепочки: super() здесь уже не вызывается

class Swimming(Animal):
    def move(self):
        print("умею плавать")
        super().move()

class Flying(Animal):
    def move(self):
        print("умею летать")
        super().move()

# Порядок родителей в скобках задаёт цепочку: Duck -> Flying -> Swimming -> Animal.
# То, что Swimming объявлен в файле раньше, роли не играет.
class Duck(Flying, Swimming):
    def move(self):
        print("утка летает и плавает")
        super().move()  # без этой строки цепочка оборвётся и остальные сообщения не появятся

# У Flying и Swimming общий предок Animal, но Animal.move() сработает один раз:
# super() передаёт эстафету дальше по цепочке, а не вызывает каждого родителя отдельно.
donald = Duck()
donald.move()  # пройдёт вся цепочка, сработают все четыре move() по очереди
# MRO - method resolution order - порядок поиска метода
print(Duck.__mro__)  # __mro__ хранит порядок в виде кортежа
print(Duck.mro())  # mro() возвращает тот же порядок списком
# Тот же метод у другого объекта ведёт себя иначе: super() смотрит на цепочку этого объекта.
fish = Swimming()
fish.move()  # здесь цепочка короче: Swimming -> Animal
print(Swimming.mro())
