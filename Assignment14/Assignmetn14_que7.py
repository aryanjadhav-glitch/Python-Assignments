number=lambda a:a%5==0

def main():
    value=int(input("enter the value :"))
    result=number(value)

    if result==True:
        print(f"{value} is divisible by 5")

    else:
         print(f"{value} is not divisible by 5")

if __name__=="__main__":
    main()