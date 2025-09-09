class Car:
    def __init__(self, model,color,year, for_sale):
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale



    def drive(self):
        print(f"Driving {self.color} {self.model}")

    def stop(self):
        print(f"Stopping {self.color} {self.model}")

    def describe(self):
        print(f"{self.year} {self.color} {self.model}")