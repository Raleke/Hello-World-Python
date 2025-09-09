
#decorator

def add_sprinkles(func):
    def wrapper(*args, **kwargs):
        print("You add Sprinkles")
        func(*args, **kwargs)
    return wrapper


def add_fudge(func):
    def wrapper(*args, **kwargs):
        print("You add Fudge")
        func(*args, **kwargs)
    return wrapper


@add_sprinkles
@add_fudge
def get_ice_cream(flavor):
    print(f"Here is your {flavor}  icecream!!!!")


get_ice_cream("vanilla")