
try:
    num = int(input('Enter an integer: '))
    a=[9,3]
    print(a[num])
except ValueError:
    print('Entered number is Invalid')
except IndexError:
    print('Entered Invalid Index')