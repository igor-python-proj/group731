
class Visitor:
    # атрибуты класса
    organisation_name = "Geeks"
    counter = 0

    def __init__(self, name):
        if not Visitor.validate_name(name):
            raise ValueError("имя не должно быть пустым")
        self.name = name
        Visitor.counter += 1

    def introduce(self):
        print(self)
        print(f"Привет, меня зовут {self.name}, я посетил {Visitor.organisation_name}")

    @classmethod
    def get_counter(cls):
        print(cls)
        return cls.counter

    # альтернативный конструктор
    @classmethod
    def from_text(cls, text):
        return cls(text.strip())

    @staticmethod
    def validate_name(name):
        if name.strip():
            return True # строка name прошла проверку
        return False   # строка name не прошла проверку

print(Visitor.counter)
igor = Visitor("Igor")
almaz = Visitor.from_text("        Almaz    ")
print(Visitor.counter)
almaz.introduce()
print(almaz.name == almaz.name.strip())
print(Visitor.get_counter())