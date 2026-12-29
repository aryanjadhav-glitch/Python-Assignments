length = lambda s: len(s) > 5

def main():
    size = int(input("Enter number of strings: "))
    data = []

    for i in range(size):
        value = input(f"Enter string {i + 1}: ")
        data.append(value)

    result = list(filter(length, data))
    print("Strings with length > 5:", result)

if __name__ == "__main__":
    main()