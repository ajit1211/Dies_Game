
print(" ---------------------- Dice Game -----------------------")
total = 0 
while True:
    num = int(input("Enter Number between 1 to 6 := "))
    if num < 1 or num > 6:
        print(" Wrong Number! Please enter between 1 to 6.")
        continue
    total += num
    print("Current Total:", total)
    if total >= 20:
        print(" Player Wins with total:", total)
        break 
