
print("1 - Addition")
print("2 - Subtraction")
print("3 - Multiplication")
print("4 - Division")

choice = input("Your choice: ")

num1 = float(input("Enter num1: "))
num2 = float(input("Enter num2: "))

if choice == "1":
    result = num1 + num2
    print("Result:", num1, "+", num2, "=", result)

elif choice == "2":
    result = num1 - num2
    print("Result:", num1, "-", num2, "=", result)

elif choice == "3":
    result = num1 * num2
    print("Result:", num1, "*", num2, "=", result)

elif choice == "4":
    if num2 != 0:
        result = num1 / num2
        print("Result:", num1, "/", num2, "=", result)
    else:
        print(" Erorr!")

else:
    print("Invalid choice!")
