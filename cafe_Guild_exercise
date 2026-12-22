import sys
import random
import re
class ISFError(Exception):
    pass
class Vault:
    def __init__(self, name, rupees):
        self.name = name
        self.rupees = rupees
    def __str__(self):
        return f" Fine-evening, {self.name}. Your balance is {round(self.rupees,2)} "
class GuildMember(Vault):
    def __init__(self, name, rupees, house):
        super().__init__(name, rupees)
        self.house = house
    @property
    def status(self):
        if self.rupees >= 1000 :
            return "VIP"
        elif self.rupees > 0 :
            return "Active"
        else :
            return "Broke"
    @classmethod
    def new_initiate(cls, name):
        houses = ["Gryffindor", "Slytherin", "Ravenclaw", "Hufflepuff"]
        house = random.choice(houses)
        return cls(name,500.0,house)
    def __add__(self, other):
        names = f"{self.name} and {other.name}"
        total = self.rupees + other.rupees
        houses = f"{self.house}-{other.house}"
        return GuildMember(names,total,houses)

    def spend(self, amount):
        if amount > self.rupees:
            raise ISFError("Insufficient funds! ")
        else:
            self.rupees -= amount
def generate_receipt_lines(member, *items, **metadata):
    """
    this generator generates receipts for the guild members
    """
    yield "=== BARISHTA RECEIPT ==="
    yield f"{member.name} and {member.house}"
    yield f" Member status: {member.status}"
    yield f" Purchased items: {','.join(items)}"
    for key, value in metadata.items():
        yield f"{key}: {value}"
    yield f"Remaining Balance: INR {member.rupees:.2f}"
def save_receipt(member, *items, **metadata):
    with open("receipts.txt", "a") as file:
        for line in generate_receipt_lines(member, *items, **metadata):
            print(line)
            file.write(line + "\n")
def main():
    promo_bonus =100.0 if "--promo" in sys.argv[1:] else 0.0
    usrname = input("enter your full name ").strip().title()
    if " " in usrname:
        first, *rest = usrname.split(" ")
    else:
        first = usrname
        rest = []
    while True:
        email = input(f"Hi {first}, enter your .com email: ").strip()
        if re.search(r"^.+@.+\.com$", email, re.IGNORECASE):
            break
        else:
            print("invalid email, try again! ")
    player = GuildMember.new_initiate(first)
    player.rupees += promo_bonus
    print(player)
    raw_menu = {"coffee": "245.50", "cookie": "35.00", "sandwich": "310.00", "cake": "190.75"}
    float_prices = list(map(float,raw_menu.values()))
    menu = dict(zip(raw_menu.keys(),float_prices))
    cart = []
    unique_items = set ()
    while True:
        action = input("\nAction [menu / order / deposit / merge / checkout / quit]: ").strip().lower()

        match action:
            case "menu":
                for item in sorted(menu):
                    print(f" {item}: {menu[item]:.2f} INR")
            case "order":
                item = input("Item to order: " ).strip().lower()
                if item in menu:
                    try:
                        player.spend(menu[item])
                    except ISFError as exc:
                        print(f"Can't complete order: {exc}")
                    else:
                        cart.append(item)
                        unique_items.add(item)
                        print(f"Added {item} to cart.")
                else:
                    print ("item not on the menu.")
            case "deposit":
                raw_amount = input("Amount to deposit (INR): ").strip()
                try:
                    amount = float(raw_amount)
                except ValueError:
                    print("Invalid amount; enter a number. ")
                else:
                    player.rupees+= amount
                    print(f"Deposited {amount:.2f} INR. Balance: {player.rupees:.2f} INR")
            case "merge":
                partner = GuildMember("Ron", 350.0, "Gryffindor")
                player = player + partner
                print(player)
            case "checkout":
                if not cart:
                    print("Your cart is empty.")
                    continue
                print("Unique items:", unique_items)
                save_receipt(player, *cart, email=email, server="Dobby")
                break
            case "quit":
                sys.exit("Goodbye!")
            case _:
                pass
if __name__ == "__main__":
    main()
