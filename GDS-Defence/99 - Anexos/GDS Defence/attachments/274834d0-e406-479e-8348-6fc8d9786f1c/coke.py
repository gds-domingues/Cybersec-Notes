amount_due = 50

while(1):
    print("Amount Due:", amount_due)
    insert_coin = input("Insert Coin: ")
    insert_coin = int(insert_coin)
    if insert_coin == 5 or insert_coin == 10 or insert_coin == 25 or insert_coin == 50:
        change_owned = amount_due - insert_coin
        if  change_owned > 0:
            amount_due = amount_due - insert_coin
        elif change_owned < 0:
             change_owned = (change_owned * (-1))
             print("Change Owed:", change_owned)
             break
        else:
             print("Change Owed:", change_owned)
             break
