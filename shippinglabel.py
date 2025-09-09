def shipping_label(*args , **kwargs ):
    for arg in args:
        print(arg, end = " ")
    print()
    #for value in kwargs.values():
      #  print(value, end = " ")

    if "apartment" in kwargs:
         print(f"{kwargs.get('street',)} {kwargs.get('apartment',)} ")
    if "pobox" in kwargs:
        print(f"{kwargs.get('pobox',)}")
    else:
        print(f"{kwargs.get('street',)}")


    print(f"{kwargs.get('city',)} {kwargs.get('state',)} {kwargs.get('zipcode',)} ")



shipping_label("Dr", "SpongeBob", "Ironsi", "III", "otolo",
               street="39 Ladipo Kasumu",
               pobox = "pobox #10001",
               apartment="8",
               city="ikeja",
               state="Lagos state",
               zipcode="12345"
               )