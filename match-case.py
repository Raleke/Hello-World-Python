def day_of_week (day):
    match day:
        case 1:
            return "Sunday"
        case 2:
            return "Monday"
        case 3:
            return "Tuesday"
        case 4:
            return "Wednesday"
        case 5:
            return "Thursday"
        case 6:
            return "Friday"
        case 7:
            return "Saturday"
        case _:
           return "Not a valid day"


print(day_of_week(2))


def is_weekend(day):
    match day:
        case "Sunday" |"Saturday":
            return True
        case "Monday" |"Tuesday" |"Wednesday" |"Thursday" |"Friday" :
            return False
        case _:
            return False

print(is_weekend("Sunday"))
print(is_weekend("Monday"))
print(is_weekend("Saturday"))
print(is_weekend("Tuesday"))