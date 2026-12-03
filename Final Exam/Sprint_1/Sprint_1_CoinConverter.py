# Program Name: Sprint_1_CoinConverter.py
# Course:       IT 3883
# Assignment:   Final Exam - Sprint 1
# Purpose:      Convert a sentence describing coins into a dollar amount.
# Resources:    Module 1-1, Module 2-1, Module 6-1 

# Read the sentence and split it into a list of words.
sentence = input()
words = sentence.split()
total = 0
valid = True

# Each coin group has a quantity and denomination, followed by and
# except for the final group. Move three positions to the next group.
for index in range(0, len(words), 3):
    quantity = int(words[index])
    coin = words[index + 1]

    # Add the value of the coins to the total in cents.
    if coin == "penny" or coin == "pennies":
        total += quantity * 1
    elif coin == "nickel" or coin == "nickels":
        total += quantity * 5
    elif coin == "dime" or coin == "dimes":
        total += quantity * 10
    elif coin == "quarter" or coin == "quarters":
        total += quantity * 25
    else:
        valid = False

# Convert cents to dollars and display two decimal places.
if valid:
    dollars = total / 100
    print(f"{dollars:.2f}")
else:
    print("Invalid denomination")
