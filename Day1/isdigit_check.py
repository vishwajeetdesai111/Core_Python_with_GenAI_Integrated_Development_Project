n = input('Enter a number: ')

if n.isdigit():
    num = int(n)
    result = num * 2
    print(f'Result of {num} * 2 = {result}')
else:
    print('Input string is not a number type')
