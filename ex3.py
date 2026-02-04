numbers = []

while True:
    s = input("Enter a number (press Enter to quit): ")
    if s == "":
        break
    numbers.append(float(s))

if numbers:
    print("Smallest number:", min(numbers))
    print("Largest number:", max(numbers))
else:
    print("No numbers entered")
