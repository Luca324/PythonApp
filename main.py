import random 

def gen(num):
	arr = []
	for i in range(0, num+10):
		arr.append(random.randint(5, num*100))
	return arr
	
print(gen(5))