n = int(input("Enter a number: ")) #taking input as of integer type from the user
fact = 1 #initializing a variable as fact holding value is 1,factorial of a every number starts with 1 
for i in range(1,n+1): #using for loop,the loop iterates fron 1 to n-1 (means starts from 1 to (n+1,{10+1,it include 10 but not 11}))
    fact *= i #(1 *= 1{i=1} == 1 ), (1 *= 2{i=2} ==2 ) ,(2 *= 3{i=3} ==6) , (6 *= 4{i=4} == 24)..............
    i == fact #fact is depending on the i,the fact value is keep on updating
    print(fact) #print function, it prints like The Factorial of n which is The product of the number.If we keep print function  under the for loop it gives only the product(means if we give n=5,then it will show only 120,it doesn't include 1 2 3 6 24)