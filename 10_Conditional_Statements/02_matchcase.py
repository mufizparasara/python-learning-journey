# 1. match-case Statement
# -> The match-case statement was introduced in Python 3.10.
# -> It is used to compare a value against multiple patterns.
# -> It is similar to switch-case statements in other programming languages.
# -> The match keyword is followed by the value or expression being checked.
# -> The case keyword defines the patterns to compare against.
# -> The underscore (_) acts as a wildcard and is commonly used as the default case.
# -> The match-case statement makes code easier to organize when checking multiple possible values.

# - Checking days using match-case
day = 3

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid day")        # Output: Wednesday


# - Creating a calculator using match-case
operator = "+"
a = 10
b = 5

match operator:
    case "+":
        print("Addition:", a + b)
    case "-":
        print("Subtraction:", a - b)
    case "*":
        print("Multiplication:", a * b)
    case "/":
        if b != 0:
            print("Division:", a / b)
        else:
            print("Cannot divide by zero.")
    case _:
        print("Invalid operator")           # Output: Addition: 15
