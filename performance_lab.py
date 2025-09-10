# 🔍 Problem 1
def most_frequent(numbers):
    if not numbers:
        return None
    frequency = {}
    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1
    max_freq = max(frequency.values())
    for num in frequency:
        if frequency[num] == max_freq:
            return num

try:
    user_input = input("Enter numbers (ex:1 2 3)")
    numbers = [int(x) for x in user_input.split()]
    result = most_frequent(numbers)
    print(f"The most frequent number is: {result}")
except ValueError:
    print("Invalid input. Please enter numbers separated by spaces.")

# 🔍 Problem 2
def remove_duplicates(nums):
    seen = set()
    result = []
    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)
    return result

try:
    user_input2 = input("Enter numbers (ex:1 2 3)")
    numbers = [int(x) for x in user_input2.split()]
    result2 = remove_duplicates(numbers)
    print(f"List with duplicates removed: {result2}")
except ValueError:
    print("Invalid input. Please enter numbers separated by spaces.")

# 🔍 Problem 3
def find_pairs(nums, target):
    seen = set()
    pairs = []
    for i in range(len(nums)):
        complement = target - nums[i]
        if complement in seen:
            pairs.append((min(nums[i], complement), max(nums[i], complement)))
        seen.add(nums[i])
    return pairs

try:
    user_input3 = input("Enter numbers (ex:1 2 3)")
    numbers = [int(x) for x in user_input3.split()]
    target = int(input("Enter the target sum: "))
    result3 = find_pairs(numbers, target)
    print(f"Pairs with sum {target}: {result3}")
except ValueError:
    print("Invalid input. Please enter numbers or a valid target sum.")

# 🔍 Problem 4
def add_n_items(n):
    capacity = 2
    lst = [0] * capacity
    size = 0
    
    for i in range(n):
        if size >= capacity:
            print(f"Resizing from {capacity} to {capacity * 2}")
            new_lst = [0] * (capacity * 2)
            for j in range(size):
                new_lst[j] = lst[j]
            lst = new_lst
            capacity *= 2
        lst[size] = i
        size += 1
    return lst[:size]

try:
    user_input4 = input("Enter the number of items to add (ex:5): ")
    n = int(user_input4)
    if n < 0:
        print("Please enter a non-negative number.")
    else:
        result4 = add_n_items(n)
        print(f"Resulting list: {result4}")
except ValueError:
    print("Invalid input. Please enter a valid number.")

# 🔍 Problem 5
def running_total(nums):
    result = []
    total = 0
    for num in nums:
        total += num
        result.append(total)
    return result

try:
    user_input5 = input("Enter numbers (ex:1 2 3)")
    numbers = [int(x) for x in user_input5.split()]
    result5 = running_total(numbers)
    print(f"Running totals: {result5}")
except ValueError:
    print("Invalid input. Please enter numbers separated by spaces.")
