even = lambda x: x % 2 == 0

def main():
    size = int(input("Enter number of elements: "))
    data = []

    for i in range(size):
        value = int(input(f"Enter element {i + 1}: "))
        data.append(value)

    result = len(list(filter(even, data)))
    print("Count of even numbers:", result)

if __name__ == "__main__":
    main()
