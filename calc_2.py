def main():
    try:
        num1 = int(input("Enter number:"))
        num2 = int(input("Enter number:"))
        tank = input("+ or - or * or /:")
        if  tank == "+":
            print(num1+num2)
        elif tank == "-":
            print(num1-num2)
        elif tank == "*":
            print(num1*num2)
        elif tank == "/":
            print(num1/num2)
        else:
            print("This is  impossible!")
    except ValueError:
            print("This is not a number!")
    except ZeroDivisionError:
        print("You can't devide by zero!")
    print("-" * 80) 
    main()
main()

        
 
