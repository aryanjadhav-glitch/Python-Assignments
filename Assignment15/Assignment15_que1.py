square = lambda x: x ** 2

def main():
    size = int(input("Enter number of elements: "))
    data = []

    for i in range(size):
        value = int(input(f"Enter element {i + 1}: "))
        data.append(value)

    result = list(map(square, data))
    print("Squares:", result)

if __name__ == "__main__":
    main()