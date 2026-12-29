divisible = lambda x: x % 3 == 0 and x % 5 == 0

def main():
    size = int(input("Enter number of elements: "))
    data = []

    for i in range(size):
        value = int(input(f"Enter element {i + 1}: "))
        data.append(value)

    result = list(filter(divisible, data))
    print("Divisible by 3 and 5:", result)

if __name__ == "__main__":
    main()