principal = 0
rate = 0
time = 0

while principal <= 0:
    principal = int(input("Enter the principal amount:"))
    if principal <=0:
        print("Principle cant be less than or equal to zero")

while rate <= 0:
    rate = int(input("Enter the rate amount:"))
    if rate <= 0:
        print("rate cant be less than or equal to zero")

while time <= 0:
     time= int(input("Enter the time in years :"))
     if time <= 0:
        print("Time in years cant be less than or equal to zero")

total = principal * pow((1 + rate/100),time)
print(f"Balance after {time} year/s : ${total:.2f}")