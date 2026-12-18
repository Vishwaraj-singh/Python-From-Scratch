import random 

com = random.choice(["rock","paper", "scissor"])


user = input("your turn : ")

if (user == "rock" and com == "scissor") or (user == "paper" and com == "rock") or (user == "scissor" and com == "paper") :
	print("you won the match")
	print(f"computer choose: {com}")
elif user == com:
	print("draw")

else:
	print(f"computer won the match , beacuse computer choose: {com}")
	
	
