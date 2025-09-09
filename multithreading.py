import threading
import time

def walk_dog(first_name,last_name):
    time.sleep(10)
    print(f"You finish walking the {first_name} {last_name}")

def take_out_trash():
    time.sleep(5)
    print("You take out trash")

def get_mail():
    time.sleep(7)
    print("You get a mail")

# walk_dog()
# take_out_trash()
# get_mail()

chore1 = threading.Thread(target=walk_dog,args=("Scobby", "Bully"))
chore1.start()

chore2 = threading.Thread(target=take_out_trash)
chore2.start()

chore3 = threading.Thread(target=get_mail)
chore3.start()

chore1.join()
chore2.join()
chore3.join()

print("All chores are complete!")
