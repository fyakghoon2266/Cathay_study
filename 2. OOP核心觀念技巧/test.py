class Animal:
    def speak(self):
        return "..."

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"


animals = [Dog(), Cat(), Dog()]
for a in animals:
    print(a.speak())

def make_animal_speak(animal: Animal):
    print(animal.speak())

make_animal_speak(Cat())


class Car:
    def __init__(self):
        self._speed = 0

    @property
    def speed(self):
        return self._speed

    def accelerate(self):
        self._speed += 10

    def brake(self):
        self._speed = max(self._speed - 10, 0)

my_car = Car()

# 呼叫加速方法
my_car.accelerate()
my_car.accelerate()

# 呼叫減速方法
my_car.brake()

# 存取並印出目前的車速
print(my_car.speed)
