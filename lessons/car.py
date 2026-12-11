# Класс - шаблон (чертёж), по которому создаются объекты;
# сам класс объектов не создаёт
class MyCar:
    # методы:
    # initialize - конструктор, инициализатор
    # Python вызывает конструктор САМ при MyCar(...)
    def __init__(self, marka, color):
        # свойства объекта
        # self - сам создаваемый объект; Python подставляет его неявно,
        # поэтому при вызове передаём только marka и color
        # слева self.marka - атрибут объекта, справа marka - параметр;
        # у каждого объекта свой набор значений атрибутов
        self.marka = marka
        self.color = color
        print(f"в конструкторе: {self}")

    # метод - функция внутри класса; через self он видит атрибуты
    # именно своего объекта: код один, а данные у объектов разные
    def drive_to(self, destination):
        # self.model = "X5"
        print(f"Машина марки {self.marka} едет в сторону {destination}")

    def change_color(self, new_color):
        self.color = new_color # меняется только у того объекта, через который вызвали метод


if __name__ == "__main__":
    # создание объекта "вызовом" класса автоматически запускает __init__;
    # car1 и car2 - два независимых объекта со своими значениями атрибутов
    car1 = MyCar("BMW", "black")
    car2 = MyCar("Audi", "silver")
    print(car1, car2)
    # к атрибуту обращаемся через точку; у каждого объекта он свой
    print(f"Car 1: {car1.color}, {car1.marka}")
    print(f"Car 2: {car2.color}, {car2.marka}")
    # тип объекта - это его класс; у встроенных типов str и list тоже есть классы
    print(type(car1))
    print(type("car"), type([1, 2, 3]))
    car2.drive_to("Токмок")
    # атрибут можно поменять снаружи напрямую, класс это не контролирует;
    # поэтому позже появится инкапсуляция через _ и @property
    car1.color = "white"
    print(f"Car 1: {car1.color}, {car1.marka}")
    car1.change_color("black")
    car2.horse_power = 100 # так делать не нужно: атрибут появится только у car2, в классе его нет
    print(f"Car 2: {car2.horse_power}, {car2.marka}")
    # у car1 атрибута horse_power нет, поэтому строка ниже упала бы с AttributeError
    # print(f"Car 1: {car1.horse_power}, {car1.marka}")
    # создать класс для персонажа игры и 1-2 объекта на его основе
    # добавить метод attack в котором у героя уменьшается энергия

