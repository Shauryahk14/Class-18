#dividing 2 numbers and handling errors
try:
    num1,num2 = eval(input("enter two numbers seperated by a comma: "))
    result = num1 / num2
    print(result)
except ZeroDivisionError:
    print("division by 0 is a error")
except SyntaxError:
    print("comma is missing. enter a numbers with a comma in between")
except:
    print("wrong input")
else:
    print("no exceptions")
finally:
    print("print no matter what")