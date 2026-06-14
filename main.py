num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print(num, "is NOT a Prime Number")
            break
    else:
        print(num, "is a Prime Number")
else:
    print(num, "is NOT a Prime Number")
    
    name = input("Enter your name: ")
age = input("Enter your age: ")
city = input("Enter your city: ")
hobby = input("Enter your hobby: ")

print("\n--- Introduction ---")
print("My name is", name)
print("I am", age, "years old")
print("I live in", city)
print("My hobby is", hobby)
print("Nice to meet you!")