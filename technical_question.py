arry1 = [1,3,2,10,16]
arry2 = [3,10,5,9,18]
common = set(arry1 + arry2)
print(common)
common = set(arry1) & set(arry2)
print(common)

res = []
for i in arry1 + arry2:
    if i not in arry1 or i not in arry2:
        res.append(i)
print(res)


num = 5
for i in range(num):
    for j in range(num):
        print("*",end=" ")
    print()

rows = 3
for i in range(1, rows + 1):
    print(" " * (rows - i) + "* " * i)


# for i in range(rows+1):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()


