def linear_search(data, target):
    for index in range(len(data)):
        if data[index] == target:
            return index
    return -1

numbers = [3, 7, 1, 9, 4, 6]
target = int(input("Enter number to search: "))

result = linear_search(numbers, target)

if result != -1:
    print(f"Number found at index {result}")
else:
    print("Number not found")
