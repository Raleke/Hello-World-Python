capitals ={ "USA": "Washington Dc.",
            "India": "New Dehli",
            "China": "Beijing",
            "Russia": "Moscow"
            }

#print(dir(capitals))
#print(help(capitals))
#print(capitals.get("Russia"))

#if capitals.get("Japan"):
   # print("The capital exists")
#else:
   # print("The capital exist")

#capitals.update({"Germany": "Berlin"})
#capitals.update({"Germany": "Detroit"})
#capitals.pop("China")
#capitals.popitem()

#keys = capitals.keys() just get keys and not values

#for key in capitals.keys():

#values = capitals.values() just get values and not keys

#for value in capitals.values():

#item = capitals.items()

for key,value in capitals.items() :
    print(f"{key}: {value}")