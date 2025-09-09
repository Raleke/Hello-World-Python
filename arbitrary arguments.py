def add(*nums):
    total = 0
    for arg in nums:
        total = total + arg
    return total

print(add(1, 2, 3, 4, 5, 6))



def name(*args):
    for arg in args:
        print(arg, end = " ")
    print()
name ("Dr", "SpongeBob", "Ironsi", "III", "otolo")




def print_address(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}: {value}")

print_address(street="39 Ladipo Kasumu",
              apartment="8",
              city= "ikeja",
              state = "Lagos state",
              zipcode = "12345")


