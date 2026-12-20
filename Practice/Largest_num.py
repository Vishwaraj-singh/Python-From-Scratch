list = [10,30,4,-20,98,54,-1,24]
largest = list[0]
index = 0

for i in range(len(list)):
	if list[i]>largest:
		largest = list[i]
		index = i

print(f"{largest} is the largest digit, at index {index}")