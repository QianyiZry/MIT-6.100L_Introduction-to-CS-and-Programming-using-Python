'''
Assume you are given a variable named number (has a numerical value). 
Write a piece of Python code that prints out one of the following strings:

positive if the variable number is positive

negative if the variable number is negative

zero if the variable number is equal to zero
'''

a = -1
if a > 0:
    print('positive')
elif a < 0:
    print('negative')
elif a == 0:
    print('zero')