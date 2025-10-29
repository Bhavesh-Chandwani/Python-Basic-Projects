def calculator():

    while True:
        try:
            a = float(input("Enter the 1st number: "))
            b = float(input("Enter the 2nd number: "))

            print("What kind of operation do you want to perform?\nPress + for Addition.\nPress - for Subtraction.\nPress * for Multiplication.\nPress / for Division.\nPress // for Floor Division.\nPress % for Modulus Operation\nPress** for Exponentiation")

            o = input(f"Enter the operator to perform the operation: ").strip()

            match o:
                case "+":
                    print(f"The result is : {a+b}")
                case "-":
                    print(f"The result is : {a-b}")
                case "*":
                    print(f"The result is : {a*b}")
                case "/":
                    if b == 0:
                        print("Error: Division by 0 is undefined")
                    else:
                        print(f"The result is : {a/b}")
                case "//":
                    if b == 0:
                        print("Error: Floor Division by 0 is undefined")
                    else:
                        print(f"The result is : {a//b}")
                case "%":
                    if b == 0:
                        print("Error: Modulus by 0 is undefined")
                    else:
                        print(f"The result is : {a%b}")
                case "**":
                    print(f"The result is : {a**b}")
                case _:
                    print(f"Enter the Valid Operator")
            
            next_calculation = input("Do another calculation (yes/no)? ").strip().lower()
            if next_calculation == "no":
                print("Exit!")
                break

        except ValueError:
            print("Please enter a valid numerical value.")
calculator()