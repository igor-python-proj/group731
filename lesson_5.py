
class Visitor:
    # атрибуты класса
    # Хранятся на самом классе, а не в каждом объекте: все объекты видят одно и то же значение.
    # Читать их можно и через объект, но менять общий счётчик нужно через класс.
    organisation_name = "Geeks"
    counter = 0

    def __init__(self, name):
        # Конструктор может отказаться создавать объект: raise прерывает __init__,
        # и объект с некорректным именем просто не появится.
        # validate_name - статический метод, его можно звать через класс ещё до создания объекта.
        if not Visitor.validate_name(name):
            raise ValueError("имя не должно быть пустым")
        self.name = name
        # Общий счётчик меняем через класс: self.counter += 1 создал бы атрибут объекта
        # и перекрыл атрибут класса. Имя класса тут жёсткое - наследник увеличит счётчик Visitor.
        Visitor.counter += 1

    def introduce(self):
        # self - это сам объект.
        # поэтому print(self) покажет класс и адрес в памяти: <__main__.Visitor object at 0x...>
        print(self)
        print(f"Привет, меня зовут {self.name}, я посетил {Visitor.organisation_name}")

    # @classmethod: первым параметром приходит cls - сам класс, а не объект,
    # поэтому метод можно звать без экземпляра: Visitor.get_counter().
    # В наследнике cls будет уже классом-наследником.
    @classmethod
    def get_counter(cls):
        print(cls)  # <class '__main__.Visitor'>
        return cls.counter

    # альтернативный конструктор
    # @classmethod как фабрика: cls(...) вызывает настоящий конструктор,
    # поэтому проверка имени в __init__ тоже выполнится.
    # Возвращает готовый объект (в отличие от __init__, который обязан вернуть None),
    # а cls вместо Visitor позволяет наследнику получить объект своего класса.
    @classmethod
    def from_text(cls, text):
        return cls(text.strip())

    # @staticmethod: нет ни self, ни cls - обычная функция, живущая в классе для порядка.
    # Состояние класса и объекта не видит, зато работает ещё до создания объекта -
    # поэтому __init__ может её использовать.
    @staticmethod
    def validate_name(name):
        if name.strip():
            return True # строка name прошла проверку
        return False   # строка name не прошла проверку

# Шпаргалка по видам методов:
#   обычный метод  - self (работает с конкретным объектом)
#   @classmethod   - cls  (работает с классом, часто фабрика объектов)
#   @staticmethod  - без параметров (утилита, лежит в классе для порядка)

print(Visitor.counter)  # 0: объектов ещё нет
igor = Visitor("Igor")
almaz = Visitor.from_text("        Almaz    ")  # фабрика: пробелы по краям обрезаны
print(Visitor.counter)  # 2: каждый вызов конструктора увеличил общий счётчик
almaz.introduce()
print(almaz.name == almaz.name.strip())  # True: имя уже очищено в from_text
print(Visitor.get_counter())  # classmethod зовём без объекта