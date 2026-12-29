addition=lambda a,b:a+b

def main():
    no1=int(input("enter the first number :"))
    no2=int(input("enter the second number :"))
    result=addition(no1,no2)

    print("Addition is :",result)

if __name__=="__main__":
    main()