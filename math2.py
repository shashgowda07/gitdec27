from math import*
def f(x):
    return x*log(x)-1.2
def df(x):
    return (1+log(x)/log(10))
a=float(input("enter the value of of a=",))
k=0
n=4
while (k<=n):
    r=a-f(a)/df(a)
    print("the require root at k=",k,"is",round(r,6))
    k=k+1
    a=r
    print("the real root is =",round(r,6))
