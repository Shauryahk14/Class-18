#try except statments
try:
    variable = int(input("enter a numeric value: "))
    print("the numeric value is", variable)
except ValueError as ex:
    print(ex)