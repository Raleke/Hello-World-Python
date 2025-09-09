
import json
import csv



#file_path = "output.json"
#file_path = "output.txt"
file_path = "output.csv"


try:
    with open(file=file_path, mode="r") as file:
        # content = file.read()
        #content = json.load(file)
        content = csv.reader(file)
        for line in content:
            print(line[2])
except FileNotFoundError:
    print("File not found")
except PermissionError:
    print("You do not have permission to read that file")

