# Задание №2 ("Иерархия")
print("=" * 30)

class Vehicle:
    _counter = 0  # Приватный атрибут класса для подсчета

    def __init__(self, brand, max_speed):
        self.brand = brand
        self.max_speed = max_speed
        Vehicle._counter += 1  # Увеличиваем счетчик

    def describe(self):
        return f"Брэнд: {self.brand}, Максимальная скорость: {self.max_speed} km/h"

    @classmethod
    def get_count(cls):
        return cls._counter


class Car(Vehicle):
    def __init__(self, brand, max_speed, fuel):
        super().__init__(brand, max_speed)
        self.fuel = fuel

    def describe(self):
        return f"Описание: {super().describe()}, Топливо: {self.fuel}"


class Bicycle(Vehicle):
    def __init__(self, brand, max_speed, gear_count):
        super().__init__(brand, max_speed)
        self.gear_count = gear_count

    def describe(self):
        return f"Описание: {super().describe()}, Количество передач: {self.gear_count}"


# Тест классов
car = Car("Nissa", 256, "АИ-98")
bike = Bicycle("Trek", 40, 21)

print(car.describe())
print(bike.describe())
print(f"Всего транспортных средств: {Vehicle._counter}")


# Задание №3 ("Полиморфизм")
print("=" * 30)

def checkout(payment_method, amount):
    print(payment_method.pay(amount))


class CreditCard:
    def __init__(self, balance):
        self.balance = balance

    def pay(self, amount):
        if amount > self.balance:
            return f"Карта: недостаточно средств (баланс: {self.balance})"
        self.balance -= amount
        return f"Карта: списано {amount}, остаток: {self.balance}"


class PayPal:
    def __init__(self, balance):
        self.balance = balance
        self.commision = 0.02

    def pay(self, amount):
        toPay = amount * (1 + self.commision)
        if toPay > self.balance:
            return f"PayPal: недостаточно средств (нужно: {toPay:.2f})"
        self.balance -= toPay
        return (f"PayPal: списано {amount} + комиссия "
                f"{amount * self.commision:.2f}, остаток: {self.balance:.2f}")


class CryptoWallet:
    def __init__(self, balance, rate=0.5):
        self.balance = balance
        self.rate = rate    # кол-во едениц за 1 у.е. валюты

    def pay(self, amount):
        units = amount * self.rate
        if units > self.balance:
            return f"Crypto Wallet: недостаточно средств (нужно: {units} ед.)"
        self.balance -= units
        return f"Crypto Wallet: конвертировано {amount} в {units} ед., остаток: {self.balance}"

# Тест
methods = [CreditCard(1000), PayPal(1000), CryptoWallet(1000)]
for m in methods:
    checkout(m, 100)


# Задание №4 ("Инкапсуляция")
print("=" * 30)

class Employee:
    def __init__(self, name, position, salary):
        self.__name = name
        self.__position = position
        self.__salary = salary

    def get_name(self):
        return self.__name

    def get_position(self):
        return self.__position

    def get_salary(self):
        return self.__salary

    def raise_salary(self, percent):
        if percent <= 0:
            raise ValueError("Процент должен быть положительным и больше нуля")
        percent = min(percent, 50)  # не более 50%
        self.__salary *= (1 + percent / 100)
        return self.__salary

    @property
    def annual_salary(self):    # Метод -> Свойство
        return self.__salary * 12
    
# Тест
employee = Employee("Трой", "Senior Developer", 200000)
print(employee.get_name(), employee.get_position(), employee.get_salary())

employee.raise_salary(20)
print(f"После повышения на 20%: {employee.get_salary()}")
employee.raise_salary(80)
print(f"После запроса на 80% (обрезано до 50%): {employee.get_salary()}")
print(f"Годовая зарплата: {employee.annual_salary}")

# Отсутствие прямого доступа
try:
    print(employee.__salary)
except AttributeError as e:
    print(f"Ошибка прямого доступа: {e}")

# Обходной способ
print(f"Обход через name mangling: {employee._Employee__salary}")   # Виновник тут name mangling


# Задание №5 ("Композиция и агрегация")
print("=" * 30)

class Student:
    def __init__(self, name, grades=None):
        self.name= name
        self.grades = grades if grades is not None else []

    def avg_grade(self):
        return sum(self.grades) / len(self.grades) if self.grades else 0

    def __str__(self):
        return f"Имя: {self.name}; Средний балл: {self.avg_grade():.2f}"


class University:
    def __init__(self, name):
        self.name = name
        self.students = []  # Агрегация - ссылки на внешние объекты

    def add_student(self, student):
        self.students.append(student)

    def best_student(self):
        if not self.students:
            return None
        return max(self.students, key=lambda s: s.avg_grade())

    def expel_student(self, name):
        for s in self.students:
            if s.name == name:
                self.students.remove(s)
                return f"{name} отчислен"
        return f"Студент: {name} не найден"

    def __str__(self):
        return f"{self.name}:\n" + "\n".join(f"   {s}" for s in self.students)

# Тест
s1 = Student("Jetstream Sam", [5, 4, 5, 5])
s2 = Student("Raiden Jack", [3, 4, 3, 4])
s3 = Student("Armstrong Steven", [5, 5, 5, 4])

uni = University("Harward")
uni.add_student(s1)
uni.add_student(s2)
uni.add_student(s3)

print(uni)
print(f"Лучший студент: {uni.best_student()}")
print(uni.expel_student("Джек"))
print(uni)

# Студент отдельно от университета (агрегация)
uni2 = University("Caltech")
uni2.add_student(s1)
print(f"\nJetsream Sam есть в обоих университетах: {s1 in uni.students}, {s1 in uni2.students}")