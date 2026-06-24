Bal = 5000
try :
    amount = int(input("Enter the amount to withdraw: "))
    if amount > Bal:
        print("Insufficient balance.")
        print("Transaction Declined")
    else: 
        print("Transaction Successful")
except money_error :
    print("It was not you it was me,sorry")
else:
    print("Transaction Successfully")
finally:
    print("please take your card")  

    print("want to show balance??")
Choice = input()
if Choice == "yes":
    print("your balance is:", Bal-amount)
    print("thank you for using our services")
else :
    print("thank you for using our services")    