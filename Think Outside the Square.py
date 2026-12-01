length = int(input('Length of side: '))
counter = 1
for i in range(length):
    if counter == 1 or counter == length:
        print('* ' * (length - 1) + '*')
        counter += 1
    else:
        print('* ' + '  ' * (length - 2) + '*')
        counter += 1
