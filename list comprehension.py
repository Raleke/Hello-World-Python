#doubles = [x*2 for x in range(1,10)]
#triples = [y*3 for y in range (1,11)]
#squares = [z*z for z in range(1,11)]
#print(squares)


fruits = ["apple", "banana", "orange"]
fruits = [fruit.upper()for fruit in fruits]
print(fruits)

fruits = ["apple", "banana", "orange"]
fruit_chars = [fruit[0]for fruit in fruits]
print(fruit_chars)


numbers = [1,-2,3,-4,5,-5,8,-7 ]
positive_nums = [num for num in numbers if num >=0]
negative_nums = [num for num in numbers if num <=0]
even_nums =[num for num in numbers if num%2 ==0]
odd_nums =[num for num in numbers if num%2 ==1]
print(odd_nums)



grades = [85,84, 97, 68, 30, 77, 90,42]
passing_grades = [grade for grade in grades if grade >=60]
print(passing_grades)