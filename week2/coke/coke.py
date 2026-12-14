def main ():
    amount = 50
    print("Amount Due:", amount)
    change_owed(amount)

def change_owed(due_amount):
    while True:
        insert_coin = int(input("Insert Coin: "))
        if insert_coin in [5, 10, 25]:
            due_amount -= insert_coin
        if due_amount <= 0:
            print("Change Owed:", due_amount*-1)
            break
        else:
            print("Amount Due:", due_amount)

main()
