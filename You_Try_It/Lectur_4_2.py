'''
Assume you are given a string of lowercase letters in variable s.
Count how many unique letters there are in the string. For
example, if
s = "abca"
Then your code prints 3. 
'''
s = input('Type a string: ')
single = ''
for i in s:
    if i not in single:
            single += i
print(len(single))
