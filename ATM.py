Bal = 5000
correct_pin = 6996

try:
    entered_pin = int(input("Enter your pin: "))
    if entered_pin != correct_pin:
        raise ValueError("Incorrect pin")

    amount = int(input("Enter the amount to withdraw: "))
    if amount <= 0:
        print("Invalid amount.")
        print("Transaction Declined")
    elif amount > Bal:
        print("Insufficient balance.")
        print("Transaction Declined")
    else:
        Bal -= amount
        print("Transaction Successful")
        choice = input("Want to show balance? (yes/no): ")
        if choice == "yes":
            print("Your balance is:", Bal)
        print("Thank you for using our services")
except ValueError as error:
    print(error)
finally:
    print("Please take your card")    
