try:
    num1,number2=eval(input("enter the 2 comma sepperated num"))
    result=num1/number2
    print("result=",result)


except ZeroDivisionError as ex:
    print("no division by zero,this is a crime",ex)
except  SyntaxError as s:
    print("num should be seperated with coma",s)
except :
    print ("invalid input")
else:
    print("no exeption occured")           
finally:
    print("goooood bye")    