def check_year(user):
	if user % 400==0 :
		return "leap year"
	elif user % 100 ==0:
		return "is not leap year"
	elif user % 4 ==0:
		return "leap year"
	else:
		return "is not leap year"


year = int(input("Enter year: "))
print(check_year(year))
