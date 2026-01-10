# ------------- NUMBER VALIDATION ------------
def numbertype(value):
    try:
        return int(value)
    except ValueError:
        try:
            return float(value)
        except ValueError:
            return None



# ------------ CALCULATOR FUNCTIONS -------------
def add(a,b):
    result = a + b
    return result

def dec(a,b):
    result = a - b
    return result

def multiply(a,b):
    result = a * b
    return result

def division(a,b):
    if b == 0:
        return None
    result = a / b
    return result
        


# -------------- MAIN PROGRAM ---------------

while True:

    print("\n ---------- MENU ---------")
    print("1. New Calculation")
    print("2. Clear")
    print("3. Exit")

    choice = input("Make your choice (1/2/3): ")

    if choice == "3":
        print("Exiting Calculator.")
        break

    elif choice == "2":
        print("Calculator cleared.")

    elif choice == "1":

        while True:
            value1 = input("Please Enter First Value : ")
            value1 = numbertype(value1) 
            if value1 is not None:
                break
            print("Invalid Number, Please enter value between (0-9)!!!")


        while True:
            operator = input("Please Select Operator Between '+ - * /' : ")
            if operator in ["+", "-", "*", "/"]:
                break

            print("Invalid Operator. Choose + - * /")


        while True:
            value2 = input("Plase Enter Second Value : ")
            value2 = numbertype(value2) 
            if value2 is not None:
                break
            print("Invalid Number, Please enter value between (0-9)")

        


        if operator == '+':
            result = add (value1, value2)
            

        elif operator == '-':
            result = dec(value1, value2)
            

        elif operator == '*':
            result = multiply(value1, value2)
            

        elif operator == '/':
            result = division(value1, value2)
            if result is None:
                print("Error : value cannot divide by zero.")
                continue

        print("Result : ", result)

    else:
        print("Invalid menu choice.")
            