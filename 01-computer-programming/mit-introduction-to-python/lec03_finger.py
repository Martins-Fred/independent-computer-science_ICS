# n = 0
# while n < 3:
#     print(n)
#     n += 1
# print("done")

# This is a simple while loop that prints the numbers 0, 1, and 2. 
# It will print each number on a new line, and then print "done" when the loop is finished.
# i earn that after a loop ends, scan the lines below it. That’s how you catch the final print("done")

# # MIT Lecture 3: Lost Forest
# n = 0
# where = input("Go left or right? ")
# while where == "right":
#     n += 1
#     if n > 2:
#         print(":(")
#     where = input("Go left or right? ")
# print("You got out!")

# # Next exercise — no new file. Below that code in lec03.py, calculate 4! (meaning 1 × 2 × 3 × 4) using a while loop. Start with x = 4, i = 1, and factorial = 1. Multiply by i, increase i, and print the result after the loop. Enter left at the forest prompt when you run the file.
# x = 4
# i = 1
# factorial = 1
# while i <= x:
#     factorial *= i
#     i += 1
# print(factorial)

# # https://www.w3schools.com/python/python_range.asp
# # range(start, stop, step)
# for j in range(1, 4, 2):
#     print(j * 2)

# # range(start, stop, step)
# for j in range(4, 0, -1):
#     print(j)

# start = 3
# end = 5
# mysum = 0
# for i in range(start, end):
#     mysum += i
# print(mysum)

# start = 3
# end = 5
# mysum = 0

# for i in range(start, end + 1):
#     mysum += i

# print(mysum)


# calculate 4! = 24 again, this time with a for loop.
# Start with x = 4 and factorial = 1. Use range(1, x + 1) to give i the values 1, 2, 3, 4. Multiply factorial by each i, then print it after the loop. Try writing it and paste your code.

# x = 4
# factorial = 1
# for i in range(1, x + 1):
#     factorial *= i
# print(factorial)

