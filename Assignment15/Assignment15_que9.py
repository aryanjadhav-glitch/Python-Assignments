from functools import reduce

multiply = lambda a, b: a * b

def main():
    size = int(input("Enter number of elements: "))
    data = []

    for i in range(size):
        value = int(input(f"Enter element {i + 1}: "))
        data.append(value)

    result = reduce(multiply, data)
    print("Product:", result)

if __name__ == "__main__":
    main()