try:
    num_1, num_2 = eval(input("Enter two numbers separated by a comma :"))
    result = num_1/num_2
    print("Result:", result)
except ZeroDivisionError :
    print("Division by Zero is error")
except SyntaxError:
    print("Please provide input in correct format")
except :
    print("Wrong input")
else:
    print("NO exception")
finally:
    print("This will be always execute")