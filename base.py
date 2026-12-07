balance = 5000
pin = 1234

print("===== WELCOME TO ATM =====")

user_pin = int(input("Enter your ATM PIN: "))

if user_pin == pin:

    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Your balance is ₹", balance)

        elif choice == "2":
            amount = int(input("Enter deposit amount: "))
            if amount > 0:
                balance += amount
                print("Money deposited successfully!")

        elif choice == "3":
            amount = int(input("Enter withdrawal amount: "))

            if amount > 0 and amount <= balance:
                balance -= amount
                print("Please collect your cash.")
            else:
                print("Insufficient balance or invalid amount!")

        elif choice == "4":
            print("Thank you for using our ATM!")
            break

        else:
            print("Invalid choice!")

else:
    print("Incorrect PIN!")