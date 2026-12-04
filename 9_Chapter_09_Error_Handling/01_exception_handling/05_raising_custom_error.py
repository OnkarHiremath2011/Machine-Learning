# 'raising custom error' is used when you need to stop program instintly when condition is NOT TRUE
# and further program will not be executed , it shows error and stop execution 

num=int(input("Enter the positive number betn 1 to 100 : "))

if(num<=0 or num>100):
    raise ValueError('Invalid Number\nEnter number betn 1 to 100 only')
else:
    print(num)