def part_a(yearly_salary, portion_saved, cost_of_dream_home):
	#########################################################################
	
	portion_down_payment = 0.25
	r = 0.05
	amount_saved = 0
	monthly_salary = yearly_salary / 12
	monthly_return = r / 12
	monthly_savings = monthly_salary * portion_saved
	down_payment = cost_of_dream_home * portion_down_payment
	months = 0
	
	###############################################################################################
	## Determine how many months it would take to get the down payment for your dream home below ##
	###############################################################################################
	
	while amount_saved < down_payment:
	    amount_saved += amount_saved * monthly_return + monthly_savings
	    months += 1
	print("Number of months:", months)
	return months