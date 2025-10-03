#jess exercises
# the use of IF-elif-else

foods = ["tuna", "mackerel", "salmon", "sardines"]
#lists
answer = input("what would you like to eat today boys?\n")
#now your asking for an input from user
if answer.lower() == "tuna":
    print(f"okay, lets have {foods[0]} for dinner!")
elif answer.lower() == "mackerel":
    print(f"okay, lets have {foods[1]} for dinner!")
elif answer.lower() == "salmon":
    print(f"okay lets have {foods[2]} for dinner!")
elif answer.lower() == "sardines":
    print(f"okay lets have {foods[3]} for dinner!")
else:
    print("sorry boys! i only have chicken")
#based on user input from lists (foods 0-3), these will be the answers printed
#if given any other answer from lists (foods) you will get the reponse under "else"

unhappy_foods = "avocado"

if unhappy_foods not in foods:""
    print(unhappy_foods + " is not on the list")
