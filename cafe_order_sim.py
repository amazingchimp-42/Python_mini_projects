def cafe_order():
    menu = {"coffee": 245, "cookie": 35, "sandwich": 310, "cake slice": 190}
    total = 0
    for it in menu:
        print(f"{it.title()} {menu[it]} INR")
    while True:
        odr = input("what would you like to order? (type 'done' to stop) ")
        if odr == "done": break
        elif odr in menu:
            total += menu[odr]
        else:
            print("invalid input try again")
    print(f"your total is {total}")
print("Welcome to Carter's Coffee!")
name=input("Please enter your name ")
first,last = name.split(" ")
print(f"Hi, {first.title()}. What would you like to order today?")
yn= input("would you like to see the menu? Please type yes/no ")
if yn =="yes":
  cafe_order()

elif yn =="no":
    print("Have a great day!")
else:
    print("invalid input")
