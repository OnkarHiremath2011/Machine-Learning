#  finally  -> a keyword is used to must print the statement and it always execute

try:
    n=int(input("enter an integr: "))
except:
    print('it is not an integer: ')


finally:
    print('it always executes')

