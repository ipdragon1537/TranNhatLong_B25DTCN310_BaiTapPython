arr = []
n = int(input("Nhập số lượng phần tử trong mảng:"))
for i in range(n):
    arr.append(int(input(f"Nhập phần tử {i+1} : ")))
if arr == []:
    print("Ko có số lớn nhất")
else:
    max_value = arr[0]
    max_index = 0
    for i in range(n):
        if arr[i] > max_value:
            max_value = arr[i]
            max_index = i
    print("Số lớn nhất:",max_value)
    print("Vị trí:",max_index)
