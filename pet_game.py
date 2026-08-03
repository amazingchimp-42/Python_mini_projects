stats = {"Hunger":50, "Energy":50, "Happiness":50}
name = input("enter your pet's name ")
def feed():
    stats["Hunger"] -= 12
    stats["Energy"] += 20
def play():
    stats["Happiness"] += 10
    stats["Energy"] -= 15
def sleep():
    stats["Energy"] += 25
    stats["Hunger"] += 50
while True:
    print(name,stats)
    print("what action do you want to take?")
    action = input(f"type 'feed' to feed {name}\n type 'play' to play with {name}\n type 'sleep' to make {name} sleep \n type 'quit' to quit \n ")
    if action == "feed":
        feed()
    elif action == "play":
        play()
    elif action == "sleep":
        sleep()
    elif action == "quit":
        break
    else:
        print("invalid command")
        continue
    if stats["Hunger"] >100 or stats["Energy"] <= 0 or stats["Happiness"] <= 0:
        print("game over")
        break
