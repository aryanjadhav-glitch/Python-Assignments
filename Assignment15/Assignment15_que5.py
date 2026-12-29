from functools import reduce

maximum = lambda a, b: a if a > b else b

def main():
    size = int(input("Enter number of elements: "))
    data = []

    for i in range(size):
        value = int(input(f"Enter element {i + 1}: "))
        data.append(value)

    result = reduce(maximum, data)
    print("Maximum element:", result)

if __name__ == "__main__":
    main()