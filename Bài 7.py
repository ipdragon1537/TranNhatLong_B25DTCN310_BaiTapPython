n = int(input("Nhập số phần tử trong mảng:"))
if n < 0:
    print("Số lượng phần tử không được âm")
elif n ==0:
    print("Mảng không có phần tử")
else:
    arr = []
    for i in range(n):
        arr.append(int(input(f"Nhập phần tử {i+1}: ")))
    is_fibonacci = True
    if n == 0:
        is_fibonacci = False
    else:
        for i in range(1,n-1):
            if arr[i] != arr[i-1] + arr[i-2]:
                is_fibonacci = False
                break
        if is_fibonacci:
            print("Là dãy số fibonacci")
        else:
            print("Không là dãy số fibonacci")
    