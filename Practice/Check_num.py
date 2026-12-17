import random

rand_num = random.randint(1,100)
tries = 0

while True:
	tries += 1
	num = int(input("Guess any number between 1 - 100 :- "))

	if num > 100 or num <1 :
		print("Invalid number! guess between 1-100")

	elif num == rand_num:
		print(f"Congratulation! you won the game in {tries} tries")
		break

	elif num > rand_num:
		print("Sorry wrong guess! go lower ")

	elif num < rand_num:
		print("Sorry wrong guess! go higer")

	else:
		print("Invalid guess")