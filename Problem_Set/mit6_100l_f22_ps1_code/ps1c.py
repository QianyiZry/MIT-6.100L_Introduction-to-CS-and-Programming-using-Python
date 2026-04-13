## 6.100A PSet 1: Part C
## Name:
## Time Spent:
## Collaborators:

##############################################
## Get user input for initial_deposit below ##
##############################################
initial_deposit = float(input('Enter the initial deposit: '))

#########################################################################
## Initialize other variables you need (if any) for your program below ##
#########################################################################
cost_of_dream_home = 800000
portion_down_payment = 0.25
months = 36
down_payment = cost_of_dream_home * portion_down_payment
##################################################################################################
## Determine the lowest rate of return needed to get the down payment for your dream home below ##
##################################################################################################
if initial_deposit >= down_payment - 100: # 钱太多
    print('Best savings rate: 0.0')
    print('Steps in bisection search: 0')
elif initial_deposit * ((1 + 1 / 12) ** 36) < down_payment -100: # 钱太少
    r = None
    print(f'Best savings rate: {r}')
    print('Steps in bisection search: 0')
else:
    low = 0
    high = 1
    guess_r = (low + high) / 2
    num_guesses = 1
    while abs(initial_deposit * ((1 + guess_r / 12) ** 36) - down_payment) > 100 and num_guesses < 100:
        if initial_deposit * ((1 + guess_r / 12) ** 36) < down_payment:
            low = guess_r
        else:
            high = guess_r
        num_guesses += 1
        guess_r = (low + high) / 2
    print(f'Best savings rate: {guess_r}')
    print(f'Steps in bisection search: {num_guesses}')


