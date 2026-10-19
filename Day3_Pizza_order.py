#Python Pizza
print("Welcome to the Pizza Order")
size = input("What size do you want? S, M, or N: ")
Pepperoni = input("Do yu want pepperoni on your pizza? Y or N:")
extra_cheese = input("Do you want extra cheese? Y or N:")
bill = 0
if size == "S":
    bill += 15
elif size == "M":
    bill += 20
elif size == "N":
    bill += 25
else:
    print("Sorry, please enter S, M, or N")
if Pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill += 3

if extra_cheese == "Y":
    bill += 1

print(f"Your bill is ${bill}")
