def part_a(yearly_salary, portion_saved, cost_of_dream_home):
	#########################################################################
	portion_down_payment = 0.25
	amount_saved = 0
	r = 0.05 # annual rate of return
	months = 0 # the number of months required to save for the down payment
	
	###############################################################################################
	## Determine how many months it would take to get the down payment for your dream home below ## 
	###############################################################################################
	down_payment = cost_of_dream_home * portion_down_payment
	while amount_saved < down_payment:
	    months += 1
	    amount_saved = yearly_salary / 12 * portion_saved + amount_saved * (1 + r / 12)
	print(months)
	return months