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
    print("Invalid input. Please enter numbers correctly")
"""
Time Complexity: O(n)
This code is 0(n) because it iterate through the list once to build the frequency dictonary,
and then reiterates the unique elements in the dictonary to find the max
frequency. In the worst case it is still O(n).

Space Complexity: O(k)
The frequency dictonary stores each unique number. In the
worst case all numbers are unique so the space needed is higher relative to
the number of elements in the dictoanry"""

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
    print("Invalid input. Please enter numbers correctly")

"""
Time Complexity: O(n)
The code iterates through the input list once. Set lookups
and additions have an avearge time complexity of O(1),
making the overall process O(n).

Space Complexity: O(k)
The set stores each unique number and the result2 list stores the
unique numbers. In the worst case al numbers are unique resulting in a
space complexity of O(n) for both the set and the list."""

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
    print("Invalid input. Please enter numbers correctly")
"""
Time Complexity: O(n)
The code iterates through the list once. For each number it checks for its
complement in the set, which has a O(1) average completion.
This makes it O(n).
 
Space Complexity: O(n)
In the worst-case scenario in seen all numbers are added to the set meaning that the space required changes
with the size of the input list."""

# 🔍 Problem 4
def add_n_items(n):
    capacity = 2
    list = [0] * capacity
    size = 0
    
    for i in range(n):
        if size >= capacity:
            print(f"Resizing from {capacity} to {capacity * 2}")
            new_list = [0] * (capacity * 2)
            for j in range(size):
                new_list[j] = list[j]
            list = new_list
            capacity *= 2
        list[size] = i
        size += 1
    return list[:size]

try:
    user_input4 = input("Enter the number of items to add (ex:5): ")
    n = int(user_input4)
    if n < 0:
        print("Please enter a positive number.")
    else:
        result4 = add_n_items(n)
        print(f"Resulting list: {result4}")
except ValueError:
    print("Invalid input. Please enter number correctly")
"""
Time Complexity: O(n)
The for loop runs as many times as there is n. While the resizing operation is constant.
The cost of copying elements is amortized making the
average time of completion O(1) for every item added. This means the overall
complexity for n is O(n).

Space Complexity: O(n)
The final list stores the n elements. New_list takes up space but the total space 
used remains proportional to n."""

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
    print("Invalid input. Please enter numbers correctly")
"""
Time Complexity: O(n)
The code iterate through the input list once performing the addition and list appendition for each element. This results in a data structure
of O(n).

Space Complexity: O(n)
Result is created to store the running total. This list will
grow to the size of the input list making it O(n)"""
