arr = []
n = int(input("Nhập số lượng phần tử trong mảng:"))
if n < 0:
    print("Số lượng phần tử không hợp lệ")
elif n ==0:
    print("Mảng không có phần tử")
else:
    for i in range(n):
        arr.append(float(input(f"Nhập phần tử {i+1} : ")))
    negative_integer = False
    count = 0
    for i in range(n):
        if arr[i] < 0:
            negative_integer = True
            count += 1 
    
    print(count)