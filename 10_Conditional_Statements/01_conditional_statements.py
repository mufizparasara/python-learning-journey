# 1. What is Conditional Statements?
# -> Conditional statements are used to make decisions in Python based on specific conditions.
# -> They allow a program to execute different blocks of code depending on whether a condition is True or False.
# -> Python uses conditional statements to control the flow of program execution.
# -> Conditional statements work with comparison operators and logical operators.
# -> Python provides if, if-else, if-elif-else, nested if, and match-case statements.
# -> Indentation is important because it defines which statements belong to a condition.
# -> Conditional statements are widely used in Data Science for filtering data, validating inputs, and making decisions.


# 2. if Statement
# -> The if statement executes a block of code only when the given condition is True.
# -> If the condition is False, the code inside the if block will be skipped.
# -> The if statement uses a colon (:) after the condition.
# -> Indentation is required for statements inside the if block.

# - Checking a condition using if
age = 20
if age >= 18:
    print("You are eligible to vote.")  # Output: You are eligible to vote.

# - Checking a False condition
age = 15
if age >= 18:
    print("You are eligible to vote.")  # Output: No output because the condition is False.


# 3. if-else Statement
# -> The if block executes when the condition is True.
# -> The else block executes when the condition is False.
# -> Only one of the two blocks will execute.
# -> The else statement does not require a condition.

# - Checking whether a person is an adult or minor
age = 17
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")   # Output: You are a minor.


# 4. if-elif-else Statement
# -> The if-elif-else statement is used to check multiple conditions.
# -> The elif keyword means "else if".
# -> You can use multiple elif statements to check different conditions.
# -> Python executes the first condition that evaluates to True.
# -> If all conditions are False, the else block executes.
# -> The else block is optional.

# - Checking student grades
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
else:
    print("Fail")       # Output: Grade B


# 5. Nested if Statements
# -> A nested if statement means placing one if statement inside another if statement.
# -> It is used when one condition depends on another condition.
# -> The inner if statement executes only when the outer condition is True.
# -> You can use nested if statements to check multiple levels of conditions.
# -> Proper indentation is important when using nested if statements.

# - Checking multiple conditions
age = 22
has_id = True

if age >= 18:
    if has_id:
        print("You are allowed to enter.")
    else:
        print("You need an ID.")
else:
    print("You are not eligible to enter.")      # Output: You are allowed to enter.


# 6. Short-Hand if Statement
# -> A short-hand if statement allows you to write an if statement in a single line.
# -> It is useful when the condition and its statement are simple.
# -> It reduces the number of lines required to write a basic if statement.
# -> It should not be used for complex conditions because it can reduce readability.

# - Writing an if statement in one line
age = 20

if age >= 18: print("You are an adult.")        # Output: You are an adult.
