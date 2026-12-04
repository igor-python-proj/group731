# Наследование
# родительский класс, суперкласс, предок
class Car:
    def __init__(self, marka, color):
        self.marka = marka
        self.color = color

    def drive_to(self, destination):
        print(f"Машина марки {self.marka} едет в сторону {destination}")

    def change_color(self, new_color):
        self.color = new_color # меняется только у того объекта, через который вызвали метод

# Дочерние классы, потомки, подклассы
# Наследование: скобки после имени класса означают "взять всё от Car".
# ElectroCar получает атрибуты marka, color и методы drive_to, change_color,
# хотя сам их не описывает - код родителя не копируется, а переиспользуется
class ElectroCar(Car):
    # свой конструктор полностью заменяет родительский, а не дополняет его,
    # поэтому родительский __init__ приходится вызывать вручную
    def __init__(self, marka, color, battery=0):
        # super() - отсылка к родительскому классу; super().__init__(...)
        # создаёт marka и color так же, как это делает Car,
        # чтобы не повторять те же строки в каждом потомке
        super().__init__(marka, color)
        # новый атрибут, которого у Car нет: он есть только у ElectroCar
        self.battery = battery

    # переопределение (override): метод с тем же именем, что у родителя,
    # заменяет его; вызов tesla.drive_to пойдёт сюда, а не в Car.
    # Python ищет метод сначала в классе самого объекта, потом у родителя
    def drive_to(self, destination):
        if self.battery > 10:
            # super().drive_to(destination)
            self.battery -= 10
            print(f"Электро-машина марки {self.marka} едет в сторону {destination}")
        else:
            print(f"Мало заряда, не могу поехать в {destination}")


    # новый метод, которого у Car нет: он работает с атрибутом battery,
    # а battery появился только в этом дочернем классе
    def charge_battery(self):
        print("Идет заряд ...")
        self.battery = 100


# SportCar ничего не меняет: pass означает "тело пустое";
# конструктор и drive_to достались от Car по наследству
class SportCar(Car):
    pass

tesla = ElectroCar("Tesla", "blue")
print(tesla.marka, tesla.color, tesla.battery)
tesla.drive_to("Бишкек")
tesla.charge_battery()
tesla.drive_to("Бишкек")

# Полиморфизм: один и тот же вызов метода работает по-разному
# в зависимости от того, объект какого класса его выполняет
car1 = Car("Mercedes", "blue")
ferrari = SportCar("Ferrari", "red")

tesla.drive_to(destination="Каракол")
car1.drive_to(destination="Каракол")
ferrari.drive_to(destination="Каракол")

vehicles = [tesla, car1, ferrari]
for v in vehicles:
    v.drive_to("Каракол")