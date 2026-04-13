your_str = input('Type a string: ')
def is_palindrome(s):
    palindrome_flag = True
    for i in range(len(s) // 2):
        if s[i] != s[len(s) - 1 - i]:
            palindrome_flag = False
            break
    return palindrome_flag
print(is_palindrome(your_str))