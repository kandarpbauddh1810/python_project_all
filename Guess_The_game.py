import random

target = random.randint(1,100)

print("\n🎉Welcome to the Guess the number game💡\n")
while True:
    Userchoice = input("\n🤔Enter your guess (1-100) or Quit press Q: \n")
    if(Userchoice=="Q"):
        break

    Userchoice = int(Userchoice)
    if (Userchoice==target):
        print("\n✅ Correct!: You Win The Game🏆🎊\n")
        break
    elif (Userchoice < target):
        print("\n❌Your Number Was too small🔽.Take Bigger Guess🔁")

    else:
        print("\n❌Your Number Was too Big🔼. Take Smaller Guess🔁")


print("\n------------------------💀Game Over💀--------------------------\n")






# from collections import Counter



# dict = {"a":1,
#         "b":1,
#         "c":2,
#         "d":2,
#         "e":3,
#         "f":4}

# count = Counter(dict.values())
# print(count)

# str = "kandarp"
# count = Counter(str)
# print(count)


# num = [1,2,3,3,2]
# print(set(num))