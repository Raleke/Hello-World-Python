def create_name(firstname,lastname):
    firstname= firstname.capitalize()
    lastname= lastname.capitalize()
    return firstname + " " + lastname

full_name = create_name("tochukwu","obinna")
print(full_name)