
import time

correct_pin = "1234"
max_attempts = 3


def pin_history(status):
    with open("pin_history.log", "a") as file:
        file.write(f"{time.ctime()} - {status}\n")


def atm_pin():
    attempts = 0

    while attempts < max_attempts:
        pin = input("Enter your ATM PIN: ")

        if pin == correct_pin:
            print("Valid PIN. Welcome sir")
            pin_history("valid pin")
            break

        else:
            attempts += 1
            print("Invalid PIN. Try again.")
            pin_history("invalid pin")

    else:
        print("Your ATM card is blocked!")
        pin_history("pin blocked")


# Main program
atm_pin()

