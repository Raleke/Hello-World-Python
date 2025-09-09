

# txt_data = "I like pizza"

import json
import csv
#txt
employees = ["ironsi", "Eugene", "salako", "tumeric"]
#json
staffs = {
    "Name": "Ich heibe Solorodo",
    "Alt": "zwangig jahre alt",
    "Beruf": "Kunstler",
    "Hobbys": "kochen, musikhoren"
}
#csv
staff = [
    ["Name", "Alt", "Beruf", "Hobbys"],
    ["Sonny", "dreibig", "ingeniur", "fusballspielen"],
    ["dirk", "funfundzwanzig", "Schauspielerin", "spazierin"],
    ["nowitzki", "neunundvierzig", "Lehrer", "Tanzen"]
]

file_path = "output.csv"

try:
    with open(file=file_path, mode="w", newline = "") as file:
        # for employee in employees:
        # json.dump(staffs, file, indent=4)
        writer = csv.writer(file)
        for row in staff:
            writer.writerow(row)
            # file.write(employee + " ")
        print(f"csv file '{file_path}' was created")
        # print(f"json file '{file_path}' was created ")
except FileExistsError:
    print("That file already exists")

