#def hello (greeting, title, first, last):
   # print(f"{greeting} {title} {first} {last}")

#hello ("Hello",  first = "Somadina", title = "sir",last = "Nwanukachi")

#for x in range(1,11):
 #   print(x,end= " ")

def get_phone(country,area,first,last):
    return f"{country}- {area}- {first} -{last}"

phone_num = get_phone (country = 234,
                       area= 91,
                       first=3866,
                        last = 2169)

print(phone_num)