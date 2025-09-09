temp = 0
is_sunny = False

if temp >=28 and is_sunny:
    print("It is so hot Outside")
    print("IT IS Sunny")
elif temp <=0 and is_sunny:
    print("It is snowy outside")
elif 28 > temp >0 and is_sunny:
    print("It is warm outside")
elif temp >= 28 and not is_sunny:
        print("It is so  not hot Outside")
        print("IT IS not Sunny")
elif temp <=0 and not is_sunny:
    print("It is not snowy outside")
elif 28 > temp >0 and not is_sunny:
    print("It is not  warm outside")
temp = 20
is_raining = True

if temp > 35 or temp < 0 or is_raining:
        print("The outdoor event is cancelled")
else:
        print("The event still holds")



