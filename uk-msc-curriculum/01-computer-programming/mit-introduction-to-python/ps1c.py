## 6.100A PSet 1: Part C
## Name:
## Time Spent:
## Collaborators:

##############################################
## Get user input for initial_deposit below ##
##############################################

initial_deposit = float(input("Enter the initial deposit: "))

#########################################################################
## Initialize other variables you need (if any) for your program below ##
#########################################################################

target = 200000
months = 36

##################################################################################################
## Determine the lowest rate of return needed to get the down payment for your dream home below ##
##################################################################################################

if initial_deposit >= target - 100:
    r = 0.0
    steps = 0
elif initial_deposit * (1 + 1 / 12) ** months < target - 100:
    r = None
    steps = 0
else:
    low = 0.0
    high = 1.0
    steps = 0
    while True:
        r = (low + high) / 2
        amount_saved = initial_deposit * (1 + r / 12) ** months
        steps += 1
        if abs(amount_saved - target) < 100:
            break
        elif amount_saved < target:
            low = r
        else:
            high = r
print("Best savings rate:", r)
print("Steps in bisection search:", steps)
