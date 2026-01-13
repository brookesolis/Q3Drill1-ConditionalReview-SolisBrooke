# Age Classifier Program
# This program determines the age group based on user input

age = int(input("Enter your age: "))

# Check age group using conditionals
if age < 13:
    print("You are a Child.")
elif age < 20:
    print("You are a Teenager.")
else:
    print("You are an Adult.")
