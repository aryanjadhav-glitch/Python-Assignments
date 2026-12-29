square=lambda a:  a*a

def main():
    value=int(input("enter the number:"))
    result=square(value)
    print(f"Square of {value} :",result)

if __name__=="__main__":
    main()