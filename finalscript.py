seats_taken = [False] * 20
print("Welcome to the Airplane Seat Selector!")
print("Seats 1-4 = First Class ($50 fee)")
print("Seats 5-12 = Emergency Exit (must accept responsibility)")
print("Seats 13-20 = Regular")
print("----------------------------------------")
while True:
    print("\nSeat Map (O = open, X = taken)")
    for i in range(20):
        mark = "X" if seats_taken[i] else "O"
        print(f"Seat {i+1}: {mark}")
    seat = int(input("\nChoose a seat number (1-20): "))
    index = seat - 1
    if seats_taken[index]:
        print("That seat is already taken! Pick another.")
        continue
    if 1 <= seat <= 4:
        print("This is a FIRST CLASS seat. Fee: $50.")
        pay = input("Do you want to pay the fee? (y/n): ").lower()
        if pay != "y":
            print("Seat NOT purchased.")
            continue
        else:
            seats_taken[index] = True
            print("First class seat purchased!")

    elif 5 <= seat <= 12:
        print("This is an EMERGENCY EXIT seat.")
        ok = input("Do you accept responsibility? (y/n): ").lower()
        if ok != "y":
            print("You must accept responsibility to sit here.")
            continue
        else:
            seats_taken[index] = True
            print("Emergency seat purchased!")
    else:
        seats_taken[index] = True
        print("Regular seat purchased!")
    more = input("\nDo you want to buy another seat? (y/n): ").lower()
    if more != "y":
        print("Thank you for flying with us!")
        break