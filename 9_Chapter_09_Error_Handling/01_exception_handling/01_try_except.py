# Exception Handeling is a process in which ERRORs are handeled
# using try:  except:
#  there are various types of ErrorHnadeling such as Value Err, Index err, etc 


a=input("Enter the number: ")
print(f"multiplication table of {a} is : ")

try:
    for i in range(1,11):
       print(f"{int(a)} X {i} = {int(a*i)}")
except  ValueError:
    print("Invalid Input Enterd !!!")

print("here is some imp code")

def sum(a,b):
    add=a+b
    return add
print(sum(6,1))