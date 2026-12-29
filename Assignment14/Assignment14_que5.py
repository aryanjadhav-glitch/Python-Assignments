number=lambda a:a%2==0

def main():
    value=int(input("enter the number:"))
    result=number(value)

    if result==True:
        print(f"{value} is even number")

    else:
        print(f"{value} is odd number ")

if __name__=="__main__":
    main()