class Animal :
    def __init__(self, name):  #Constructor
        self.name = name
        self.is_alive = True



    def eat(self):
        print(f"{self.name} eats!")

    def sleep(self):
        print(f"{self.name} is fast asleep!")


class Dog(Animal):
    def speak(self):
        print("BARK!!!!")

class Cat(Animal):
    def speak(self):
        print("Meow!!!")

class Hund(Animal):
    def speak(self):
        print("Wow!!")

class Fish(Animal):
    def speak(self):
        print("shuuu!!")


dog = Dog("Bulldog")
cat = Cat("Hamster")
hund = Hund("Hunger")
fish = Fish("Fish")

print(dog.name)
print(cat.name)
print(dog.is_alive)
dog.eat()
cat.eat()
hund.eat()
fish.eat()
dog.sleep()
cat.sleep()
hund.sleep()
fish.sleep()

dog.speak()
cat.speak()
hund.speak()
fish.speak()