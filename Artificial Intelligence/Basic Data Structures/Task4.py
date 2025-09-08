def binsearch(array, target):
    start = 0
    end = len(array) - 1

    while start <= end:
        mid = (start + end) // 2

        if array[mid] == target:
            return mid
        elif array[mid] < target:
            start = mid + 1
        else:
            end = mid - 1

    return -1  


Numbers = [18,38,43,52]
target = 52

result = binsearch(Numbers, target)

if result != -1:
    print(f"Values found at {result}.")
else:
    print("Value not found.")

