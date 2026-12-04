# why we use finally: keyword?
# Bcz , when we use a function it returns a value if program does not execute 
# then print() stmnt does not execute BUT fianlly: always executes

def sum(a,b):
        try:
            add=a+b
            print(add)
            return 1
        except ValueError:
            print("An error occured !!!")
            return 0
        
        finally:
                 print("Used finally: statement")

        print("Always execute")                 #here print() statement does not execute due to in function

x=sum(2,5)
print(x)