# This lecture covers strings, input and output, comparisons, if statements and indentation
# First concept. A string is text in quotes. + joins strings. Multiplying a string by a whole number repeats it.

from asyncio import run


b = ":"
c = ")"
s1 = b + 2 * c
print(s1)
# outcome
#:))

s = "ABC d3f ghi"
print(s[4:0:-1])
# outcome
# d CB

# ask the user for a verb. If they enter run, print:
# I can run better than you!
# run run run run run
# input_verb = input("Enter a verb: ")
# print(f"I can {input_verb} better than you!")
# print(f"{input_verb} " * 5)

# assume number already has a numeric value. Write if, elif and else code that prints exactly one of positive, negative or zero. Test it with 4, -2 and 0, then send me your code and outputs together.
# number = 4
# if number > 0:
#     print("positive")
# elif number < 0:
#     print("negative")
# else:
#     print("zero")

# number = -2
# if number > 0:
#     print("positive")   
# elif number < 0:
#     print("negative")
# else:
#     print("zero")

# number = 0
# if number > 0:  
#     print("positive")
# elif number < 0:
#     print("negative")
# else:
#     print("zero")

#    Set secret = 7, read a guess with int(input(...)), then print too low, too high or correct. Send your code and results for 5, 9 and
# 7 together.
secret = 7 
guess = int(input("Enter a guess: "))
if guess < secret:
    print("too low")
elif guess > secret:
    print("too high")
else:
    print("correct")