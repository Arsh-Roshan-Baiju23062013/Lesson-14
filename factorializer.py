def f(n):
    if n==1 or n==0:
        return 1
    else:
        return n*f(n-1)
n=int(input("Enter a number of your choice and i will find its factorial: ")) 

if n<0:
    print("Please do not type a negative integer")
else:
    print(f"Factorial of {n} is {f(n)}")
    