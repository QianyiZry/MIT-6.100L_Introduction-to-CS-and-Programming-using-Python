'''
Assume you are given an integer 0 <= N <= 1000. 
Write a piece of Python code that uses bisection search to guess N. 
The code prints two lines: count: with how many guesses it took to find N, and answer: with the value of N. 
Hints: If the halfway value is exactly in between two integers, choose the smaller one.
'''

N = int(input('Type an integer: '))
low = -1
high = 1001
guess = int((low + high) / 2) # solution中为 (low + high) // 2
guesses_num = 0 # solution中为1
while guess != N:
    guesses_num += 1
    if guess < N:
        low = guess
    else:
        high = guess
    guess = int((low + high) / 2)
print(f"Number of guesses is {guesses_num}")
print(f"N is {guess}")