def Calculator():
	#get user input
	num1=float(input('Enter First Number:'))
	num2=float(input('Enter Second Number:'))
	sign=input('Enter Operator +,-,*,/:')
	if sign=='+':
		result=num1+num2
	elif sign=='-':
		result=num1-num2
	elif sign=='*':
		result=num1*num2
	elif sign=='/':
		result=num1/num2
	else:
		print('Invalid Operator')
	print(f"{num1}{sign}{num2}={result}")
Calculator()
	