secret_number = int(input('Type a secret number: '))
find_flag = False
for i in range(1, 11):
    if i == secret_number:
        find_flag = True
        print(f'The secret number is {i}.')
if find_flag == False:
    print('It did not find it.')
