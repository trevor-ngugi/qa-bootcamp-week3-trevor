#create a function
def sayHello(name='sam'):
    print(f'hello {name}')

sayHello()

#return values
def getSum(num1,num2):
    total=num1+num2
    return total

num=getSum(3,4)

print(num)


#lambda function
getSum=lambda num1,num2:num1+num2
print(getSum(10,4))