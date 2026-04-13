'''
Assume you are given a positive integer variable named N. 
Write a piece of Python code that finds the cube root of N. 
The code prints the cube root if N is a perfect cube or it prints error if N is not a perfect cube. 
Hint: use a loop that increments a counter—you decide when the counter should stop.
'''

N = int(input('Type a positive integer: '))
cube_root_flag = False
for i in range(1, N+1):
    if i**3 == N:
        cube_root_flag = True
        print(f'The cube root of {N} is {i}.')
        break
if cube_root_flag == False:
    print('error')
    