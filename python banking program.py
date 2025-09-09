
def show_balance(balance):
    print(f"Your balance is ${balance: .2f}")

def deposit():
    print("***************")
    amount = float(input("Enter the desirable amount of your choice to deposit: "))

    if amount < 0:
        print("That's not a valid amount.")
        return 0
    else:
        return amount

def withdraw(balance):
    print("***************")
    amount = float(input("Enter the desirable amount you want to withdraw: "))

    if amount > balance:
        print("insufficient balance.")
        return 0
    elif amount <0:
        print("Amount must be greater than zero")
        return 0
    elif amount <= balance:
        print("withdrawn.")
        return 0
    else:
        return amount


def main():
    balance = 0
    is_running = True

    while is_running:
        print("***************")
        print("---------Banking Program----------------")
        print("***************")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        print("***************")

        choice1 = input("Enter your choice (1-4): ")

        if choice1 == "1":
            show_balance(balance)
        elif choice1 == "2":
            balance = balance + deposit()
        elif choice1 == "3":
            balance -=  withdraw(balance)
        elif choice1 == "4":
            is_running = False
        else:
            print("***************")
            print("Invalid choice")
            print("***************")
    print("***************")
    print("Thank you and have a nice day")
    print("***************")

if __name__ == "__main__":
    main()