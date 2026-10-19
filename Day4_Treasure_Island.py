print("Welcome to the treasure island ")
print("Your mission is to find the treasure")
want_to_go = input("You are at a cross raod. where do you want to go? Type \"left\" or \"right\" ").lower()
if want_to_go == "left":
    swim_or_wait = input("Do you want to swim or wait? Type \"swim\" or \"wait\" ").lower()
    if swim_or_wait == "wait":
        door = input("in which door? Type \"Red\" or \"Yellow\" or \"Green\" ").lower()
        if door == "Red":
            print("Burned by fire Game over")
        elif door == "Yellow":
            print("You win! ")
        elif door == "Green":
            print("Eaten by beast Game over")
        else :
            print("Game Over")
    else :
        print("Attach by traut game over")
else :
    print("Fall into a hole game over")