number=lambda a,b:  a>b 

def main():
    no1=int(input("enter the number:"))
    no2=int(input("enter the number:"))
    result=number(no1,no2)
    if no1==no2:
        print("number are equal")
    
    elif result==False:
        print(f"{no1} is minimum number")

    else:
        print(f"{no2} is minimum number")

    
if __name__=="__main__":
    main()