# name = "rajesh"

# if name =="Rajesh":
#     print(f"Hello {name}, Welcome to the world of Python programming!")
# else:
#     print(f"Hello {name}, You are not Rajesh!")

name = input("Enter signal color: ")

if name == "red" or name == "Red":
    print("Stop! The signal is red.")
elif name == "yellow" or name == "Yellow":
    print("Caution! The signal is yellow.")
elif name == "green" or name == "Green":
    print("Go! The signal is green.")

else:
    print("Invalid signal color entered.")