def palindrome_checker(a):
	copy = a
	rev = 0

	while a>0:
		rev = rev * 10 + a%10
		a= a//10

	if copy == rev:
		print("It is a palindrome")
	else:
		print("It is not palindrome")

x = int(input("Enter digit to check palindrome or not : "))
palindrome_checker(x)
