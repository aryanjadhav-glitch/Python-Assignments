number=lambda a,b:  a>b 

def main():
    no1=int(input("enter the number:"))
    no2=int(input("enter the number:"))
    result=number(no1,no2)
    if no1==no2:
        print("number are equal")
    
    elif result==True:
        print(f"{no1} is greater number")

    else:
        print(f"{no2} is greater number")

    
if __name__=="__main__":
    main()