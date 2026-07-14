import time
from datetime import datetime
from colorama import Fore, Style


class Customer():
    def __init__(self, first_name, last_name, pin, balance):
        self.first_name = first_name
        self.last_name = last_name
        self.pin = pin
        self.balance = balance

    def print_welcome_message(self):
        print(f"{Fore.GREEN}Welcome {self.first_name} {self.last_name}{Style.RESET_ALL}")

    def check_pin(self, entered_pin):
        return entered_pin == self.pin


def get_pin_input():
    entered_pin = input("Enter your PIN: ")
    while not entered_pin.isdigit() or len(entered_pin) != 4:
        print(f"{Fore.RED}PIN must be exactly 4 digits{Style.RESET_ALL}")
        entered_pin = input("Enter your PIN: ")
    return int(entered_pin)


def run_atm_menu(customer):
    withdraw_amounts = {"1": 50, "2": 100, "3": 150, "4": 300}

    while True:
        print(f"{Fore.BLUE}ATM MENU:{Style.RESET_ALL}")
        print("Press button d to Deposit Money")
        print("Press button w to Withdraw Money")
        print("Press button c to Check your Balance")
        print("Press button q to Quit")
        print("Press button p to change PIN_CODE")
        print("Press button r to create RECIPE")

        menu_choice = input("Choose an option: ")

        if menu_choice == "d":
            amount = int(input("How much money would you like to deposit? "))
            if amount % 10 != 0:
                print(f"{Fore.RED}Deposits must be a combination of 20, 50, or 100 NIS bills{Style.RESET_ALL}")
            else:
                print("Processing...")
                time.sleep(2)
                customer.balance += amount
                print(f"{Fore.GREEN}Money Deposited{Style.RESET_ALL}")

        elif menu_choice == "w":
            print("How much would you like to Withdraw?")
            print("1 - 50, 2 - 100, 3 - 150, 4 - 300, 5 - other")
            withdraw_choice = input("Choose an option: ")

            if withdraw_choice in withdraw_amounts:
                amount = withdraw_amounts[withdraw_choice]
            elif withdraw_choice == "5":
                amount = int(input("How much would you like to Withdraw? "))
            else:
                print(f"{Fore.RED}Invalid option, please try again{Style.RESET_ALL}")
                continue

            if amount > customer.balance:
                print(f"{Fore.RED}operation cancelled, you don't have enough balance{Style.RESET_ALL}")
            else:
                print("Processing...")
                time.sleep(2)
                customer.balance -= amount
                print(f"{Fore.GREEN}Money dispensed{Style.RESET_ALL}")

        elif menu_choice == "c":
            print(f"{Fore.GREEN}Your current Balance is {customer.balance} NIS{Style.RESET_ALL}")

        elif menu_choice == "p":
            print("Enter your new PIN")
            new_pin = get_pin_input()
            customer.pin = new_pin
            print(f"{Fore.GREEN}PIN updated{Style.RESET_ALL}")

        elif menu_choice == "r":
            now = datetime.now().strftime("%d/%m/%y %H:%M:%S")
            print(f"{Fore.YELLOW}Hello {customer.first_name} {customer.last_name},")
            print(f"At this moment DATE: {now} you got {customer.balance} NIS in you account")
            print(f"Thank you for using our ATM")
            print(f"Good Bye!{Style.RESET_ALL}")
            break

        elif menu_choice == "q":
            print(f"{Fore.BLUE}GOODBYE {customer.first_name.upper()}, HAVE A NICE DAY{Style.RESET_ALL}")
            break

        else:
            print(f"{Fore.RED}Invalid option, please try again{Style.RESET_ALL}")


customers = [
    Customer("Avi", "Cohen", 1234, 1000),
    Customer("Yossi", "Cohen", 6543, 500),
    Customer("Yuri", "Levi", 5852, 800),
]

first_name = input("Enter your first name: ")

current_customer = None
for customer in customers:
    if customer.first_name.lower() == first_name.lower():
        current_customer = customer
        break

if current_customer is None:
    print(f"{Fore.RED}No customer found with that name{Style.RESET_ALL}")
else:
    current_customer.print_welcome_message()
    entered_pin = get_pin_input()

    while not current_customer.check_pin(entered_pin):
        print(f"{Fore.RED}Wrong PIN{Style.RESET_ALL}")
        entered_pin = get_pin_input()

    run_atm_menu(current_customer)
