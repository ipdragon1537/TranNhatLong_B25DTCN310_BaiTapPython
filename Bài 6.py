n = int(input("Nhập số phần tử trong mảng"))
if n < 0:
    print("Số lượng phần tử không được âm")
elif n ==0:
    print("Mảng không có phần tử")
else:
    arr = []
    for i in range(n):
        arr.append(int(input(f"Nhập phần tử {i+1}: ")))
    unique_list = list(set(arr))
    unique_list.sort()
    if len(unique_list) < 2:
        print("Không có số lớn thứ 2 trong mảng")
    else:
        print(unique_list[-2])