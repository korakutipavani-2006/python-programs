def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact
def ncr(n,r):
    return factorial(n)//(factorial(r)*factororial(n-r))
print(ncr(5,2))
