## 6.100A PSet 1: Part B
## Name:
## Time Spent:
## Collaborators:

##########################################################################################
## Get user input for yearly_salary, portion_saved, cost_of_dream_home, semi_annual_raise below ##
##########################################################################################
yearly_salary = float(input('Enter your yearly salary: '))
portion_saved = float(input('Enter the percent of your salary to save, as a decimal: '))
cost_of_dream_home = float(input('Enter the cost of your dream home: '))
semi_annual_raise = float(input('Enter the semi-annual raise, as a decimal: '))

#########################################################################
## Initialize other variables you need (if any) for your program below ##
#########################################################################
portion_down_payment = 0.25
amount_saved = 0
r = 0.05 # annual rate of return
months = 0 # the number of months required to save for the down payment
down_payment = cost_of_dream_home * portion_down_payment

###############################################################################################
## Determine how many months it would take to get the down payment for your dream home below ## 
###############################################################################################
while amount_saved < down_payment:
    amount_saved += amount_saved * r / 12 # ▲ 先计算投资回报
    amount_saved += yearly_salary / 12 * portion_saved # ▲再计算月工资存入的部分
    months += 1 
    if months % 6 == 0: 
        yearly_salary *= (1 + semi_annual_raise) 
print(months)


# 自己原来的写法：
'''
yearly_salary = float(input('Enter your yearly salary: '))
portion_saved = float(input('Enter the percent of your salary to save, as a decimal: '))
cost_of_dream_home = float(input('Enter the cost of your dream home: '))
semi_annual_raise = float(input('Enter the semi-annual raise, as a decimal: '))

portion_down_payment = 0.25
amount_saved = 0
r = 0.05 # annual rate of return
months = 0 # the number of months required to save for the down payment
salary_saved = 0
investment_saved = 0

down_payment = cost_of_dream_home * portion_down_payment
while amount_saved < down_payment:
    investment_saved = amount_saved * (1 + r / 12)
    salary_saved += yearly_salary / 12 * portion_saved
    amount_saved = investment_saved + salary_saved # 错: 这里的salary_saved应该是每月的增量, 但是实际却是之前所有月份的累加值
    if months % 6 == 0 and months != 0: 
        yearly_salary *= (1 + semi_annual_raise)
    months += 1 # 错：此处计算出的月份表示已经过完了这么多月，之后才判断是否涨薪(过完6个月，则下月开始涨薪)
print(months)
'''

# 原来的写法更正后如下（只包括第三部分，已通过test case）：
'''
investment_saved = 0
salary_saved = 0

while amount_saved < down_payment:
    investment_saved = amount_saved * (1 + r / 12)
    salary_saved = yearly_salary / 12 * portion_saved
    amount_saved = investment_saved + salary_saved 
    months += 1 # 此处计算出的月份表示已经过完了这么多月
    if months % 6 == 0: 
        yearly_salary *= (1 + semi_annual_raise) 
print(months)
'''