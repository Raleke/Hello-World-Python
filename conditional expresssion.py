num = 5
print( "Positive " if num >0 else "Negative")

num = 43
result =("Even" if num%2 == 0 else "Odd")
print(result)

#aka ternanry operators


num = 5
a=9
b=99

max_num = a if a>b else b
min_num = a if a<b else b

print(max_num)
print(min_num)


age = 2

status = "Adult" if age >18 else "Child"
print(status)

temp = 30
weather = "HOT" if temp> 20 else"Cold"
print(weather)

user_role = "Admin"
access_level = "Full access" if user_role == "Admin" else"No access"
print(access_level)
