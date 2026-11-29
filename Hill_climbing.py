def f(x):
    return -x**2 +6*x +2

x=int(input("Enter the starting point: "))

while True:
    print(x,f(x))
    if f(x+1)>f(x):
        x=x+1
    elif f(x-1)>f(x):
        x=x-1
    else:
        break

print("Highestpoint at x= ",x)
print("Maximum value= ",f(x))
