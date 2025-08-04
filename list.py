a=eval(input("Enter The List : "))
b=[]
for i in a:
    if i%2==0:
        b.append(i)
print("The List Is : " ,b)