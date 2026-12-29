greatest = lambda a, b, c: a if (a >= b and a >= c) else (b if b >= c else c)

def main():
    no1 = int(input("Enter first number: "))
    no2 = int(input("Enter second number: "))
    no3 = int(input("Enter third number: "))

    result = greatest(no1, no2, no3)

    if no1 == no2 == no3:
        print("All three numbers are equal")
    else:
        print(f"{result} is the greatest number")

if __name__ == "__main__":
    main()