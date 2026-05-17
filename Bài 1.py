arr = []
n = int(input("Nhập số lượng phần tử trong mảng:"))
for i in range(n):
    arr.append(input(f"Nhập phần tử {i+1} :"))
is_number_gt10 = False
for i in range(n):
    if int(arr[i]) > 10:
        print(arr[i],end = " ")
        is_number_gt10 = True
if not is_number_gt10:
    print("Không có số nào lớn hơn 10")