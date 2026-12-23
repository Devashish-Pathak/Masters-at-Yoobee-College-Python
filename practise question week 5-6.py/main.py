import json
import os
# firstly shopper class
class Shopper:
    def __init__(self, name, budget):
        self.name = name
        self.starting_budget = budget
        self.remaining_budget = budget
        self.selected_gifts = []


# then gift class
class Gift:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def can_afford(self, remaining_budget):
        return self.price <= remaining_budget


# lading gifts from json file
file_path = os.path.join(os.path.dirname(__file__), "gifts.json")

with open(file_path, "r") as file:
    gifts = json.load(file)

catalogue = []

for gift in gifts:
    catalogue.append(Gift(gift["name"], gift["price"]))


# asking for shopper details
print("Welcome to Christmas Gift Budget Planner!")

name = input("Enter your name: ")
budget = int(input("Enter your budget (NZD): $"))

shopper = Shopper(name, budget)


# selecting gifts
while True:
    print("\nChristmas Gift Catalogue")

    for number, gift in enumerate(catalogue, start=1):
        print(f"{number}. {gift.name} - ${gift.price}")

    print("0. Finish shopping")
    print(f"Remaining budget: ${shopper.remaining_budget}")

    try:
        choice = int(input("Choose a gift: "))
    except ValueError:
        print("Invalid choice. Please enter a number.")
        continue

    if choice == 0:
        break

    if choice < 1 or choice > len(catalogue):
        print("Invalid choice. Please try again.")
        continue

    gift = catalogue[choice - 1]

    if gift.can_afford(shopper.remaining_budget):
        shopper.selected_gifts.append(gift)
        shopper.remaining_budget -= gift.price
        print(f"{gift.name} added successfully!")
    else:
        print("You do not have enough budget for this gift.")


# displaying spending summary
print("\n--- Shopping Summary ---")
print(f"Shopper: {shopper.name}")
print(f"Starting budget: ${shopper.starting_budget}")

print("Selected gifts:")

for gift in shopper.selected_gifts:
    print(f"- {gift.name}: ${gift.price}")

total_spent = shopper.starting_budget - shopper.remaining_budget

print(f"Total spent: ${total_spent}")
print(f"Remaining budget: ${shopper.remaining_budget}")
print("Merry Christmas!")