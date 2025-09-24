print("Welcome To Carculator App")

num1=float (input ("Entre Your Frist Numbre: "))
oper=input("Choose An Operation (+,-,*,/,%) : ")
num2=float (input ("Entre Your Second Numbre: "))

print("------------------------------------")

if oper=="+" :
    result=num1+num2
    print(num1,"+",num2,"=",result)
if oper=="-" :
    result=num1-num2
    print(num1,"-",num2,"=",result)
if oper=="*" :
    result=num1*num2
    print(num1,"*",num2,"=",result)
if oper=="/" :
    result=num1/num2
    print(num1,"/",num2,"=",result)
if oper=="%" :
    result=num1%num2
    print(num1,"%",num2,"=",result)

