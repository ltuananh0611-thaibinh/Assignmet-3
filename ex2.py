while True:
    inch = float(input("Enter inches: "))
    if inch < 0:
        print("Program ended.")
        break
    cm = inch * 2.54
    print(f"{inch} inches = {cm} cm")
