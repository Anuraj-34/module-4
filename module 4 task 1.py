a= int(input('Enter the number for getting its factorial:'))
def factorial(a):
    if a<1:
        return 1
    else:
        return a*factorial(a-1)

result = factorial(a)
print(result)
























