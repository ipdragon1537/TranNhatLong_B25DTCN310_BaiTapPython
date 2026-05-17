n = int(input("Nhập n:"))
if n < 0:
    print("Số lượng phần tử không được âm")
elif n ==0:
    print("Mảng ko phần tử:")
else:
    arr = []
    print("Nhập ký tự:")
    for i in range(n):
        char = input()
        arr.append(char)
    
    total = 0
    is_number = False
    for char in arr:
        if char.lstrip('-').isdigit():
            total += int(char)
            is_number = True
    if is_number:
        print(total)
    else:
        print("Không có phần tử nào là số")