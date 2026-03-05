def algorithm_1():
    num = int(input("Type a number: "))
    if num > 7:
        print("Hello")
    else:
        print(f"{num} is not greater than 7")

def algorithm_2():
    name = input("Enter a name: ")
    if name == "John":
        print(f"Hello, {name}")
    else:
        print("There is no such name")

def algorithm_3():
    nums = input("Input numbers: ")
    nums = [int(num) for num in nums.split()]
    multiples_of_three = []
    for num in nums:
        if num % 3 == 0:
            multiples_of_three.append(num)
    print(f"These are the multiples of three {multiples_of_three}")

choice = input("Hello, choose an algorithm: \n"
      "1. Number Algorithm\n"
      "2. Name Algorithm\n"
      "3. Array Algorithm\n")

if choice == "1":
    algorithm_1()
elif choice == "2":
    algorithm_2()
elif choice == "3":
    algorithm_3()
else:
    print("Please only choose 1,2, or 3")

# Answer the questions:
# The sequence is incorrect. What needs to be done is the last square bracket needs to be removed.
