import random
def spin_row():
    symbols =["🍒", "🍉", "🍋", "🔔", "🌟"]

    #results = []
    #for symbol in range(3):
        #results.append(random.choice(symbols)
    #return results


    return [random.choice(symbols) for _ in range(3)]

def print_row(row):
    print(" | " .join(row))


def get_payout(row, bet):
    if row[0] == row[1] ==row[2]:
        if row[0] == "🍒" :
            return bet *100
        elif row [0] == "🍉":
            return bet * 200
        elif row [0] == "🍋":
            return bet * 300
        elif row [0] == "🔔":
            return bet * 400
        elif row [0] == "🌟":
            return bet * 500
    return 0
def main():
    balance = 100

    print("**********************")
    print("Welcome to Slot Machine!")
    print("Symbols: 🍒🍉🍋🔔🌟")
    print("**********************")


    while balance > 0:
        print(f"Current balance: ${balance}")
        bet = input("Place your bet amount:")

        if not bet.isdigit():
            print("Please enter a valid number")
            continue

        bet = int(bet)

        if bet > balance :
            print("Sorry, you don't have enough money")
            continue

        if bet <=0:
            print("Bet must be greater than 0")
            continue

        balance -= bet

        row = spin_row()
        print("Spinning 🎰....\n")
        print_row(row)


        payout = get_payout(row,bet)

        if payout > 0:
            print(f"You won ${payout}")
        else:
            print("sorry , you lost this round ")

        balance += payout
        play_again = input("Do you want to spin again? (Y/N):").upper()

        if play_again != "Y":
            break

    print("Thank you for playing")
    print(f"Game over! Your final balance is ${balance}")


if __name__ == "__main__":
    main()