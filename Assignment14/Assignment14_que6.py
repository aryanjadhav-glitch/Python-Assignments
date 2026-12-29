number=lambda a:a%2==0

def main():
    value=int(input("enter the number:"))
    result=number(value)

    if result==False:
        print(f"{value} is odd number")

    else:
        print(f"{value} is even number ")

if __name__=="__main__":
    main()