import random

rand_num = random.randint(1,100)


while True:
	num = int(input("Guess any number between 1 - 100 :- "))

	if num > 100 or num <1 :
		print("Invalid number! guess between 1-100")

	elif num == rand_num:
		print("Congratulation! you won the game...")
		break

	elif num > rand_num:
		print("Sorry wrong guess! go lower ")

	elif num < rand_num:
		print("Sorry wrong guess! go higer")

	else:
		print("Invalid guess")