def numbertype(value):
    try:
        return int(value)
    except ValueError:
        try:
            return float(value)
        except ValueError:
            return None



def add(a,b):
    result = a + b
    print(result)

def dec(a,b):
    result = a - b
    print(result)

def multiply(a,b):
    result = a * b
    print(result)

def division(a,b):
    if b == 0:
        exit()
    else:
        result = a / b
        print(result)
        


while True:
    value1 = input("Please Enter First Value : ")
    value1 = numbertype(value1) 
    if value1 is not None:
        break
    print("Invalid Number, Please enter value between (0-9)!!!")

operator = input("Please Select Operator Between '+ - * /' : ")


while True:
    value2 = input("Plase Enter Second Value : ")
    value2 = numbertype(value2) 
    if value2 is not None:
        break
    print("Invalid Number, Please enter value between (0-9)")

   


while True:
    if operator == '+':
        add (value1, value2)
        break

    elif operator == '-':
        dec(value1, value2)
        break

    elif operator == '*':
        multiply(value1, value2)
        break

    elif operator == '/':
        division(value1, value2)
        break

    else:
        print('Please choose operator between + - * /')
    
    operator = input("Please Select Operator Between '+ - * /' : ")