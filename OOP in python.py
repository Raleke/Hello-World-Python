from car import Car

car1 = Car("G-Wagon", "aquamarine", 2025, False )
car2 = Car("1969 Volkswagen Beetle", "ash", 1969, True )
car3 = Car ("Shelby GT500", "blue", 1967, False )

print(car2.model)

car2.drive()
car3.stop()
car1.describe()
car2.describe()