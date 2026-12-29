square=lambda a:  a**3

def main():
    value=int(input("enter the number:"))
    result=square(value)
    print(f"Cube of {value} :",result)

if __name__=="__main__":
    main()