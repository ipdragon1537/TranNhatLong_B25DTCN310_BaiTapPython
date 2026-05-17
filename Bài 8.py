def is_prime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True

arr = []
n = 0

while True:
    print("================== MENU ==================")
    print("1. Nhập số phần tử cần nhập và giá trị các phần tử")
    print("2. In ra giá trị các phần tử đang quản lý")
    print("3. In ra giá trị các phần tử chẵn và tính tổng")
    print("4. In ra giá trị lớn nhất và nhỏ nhất trong mảng")
    print("5. In ra các phần tử là số nguyên tố trong mảng và tính tổng")
    print("6. Nhập vào một số và thống kê trong mảng có bao nhiêu phần tử đó")
    print("7. Thêm một phần từ vào vị trí chỉ định")
    print("8. Thoát")
    print("==========================================")
    
    choice = int(input("Lựa chọn của bạn: "))
    
    if choice == 1:
        n = int(input())
        arr = []
        for _ in range(n):
            arr.append(int(input()))
            
    elif choice == 2:
        for i in range(n):
            print(arr[i], end=" ")
        print()
        
    elif choice == 3:
        sum_val = 0
        for i in range(n):
            if arr[i] % 2 == 0:
                print(arr[i], end=" ")
                sum_val += arr[i]
        print(f"\nTong: {sum_val}")
        
    elif choice == 4:
        if n > 0:
            max_val = arr[0]
            min_val = arr[0]
            for i in range(1, n):
                if arr[i] > max_val:
                    max_val = arr[i]
                if arr[i] < min_val:
                    min_val = arr[i]
            print(f"Max: {max_val}\nMin: {min_val}")
            
    elif choice == 5:
        sum_val = 0
        for i in range(n):
            if is_prime(arr[i]):
                print(arr[i], end=" ")
                sum_val += arr[i]
        print(f"\nTong: {sum_val}")
        
    elif choice == 6:
        x = int(input())
        count = 0
        for i in range(n):
            if arr[i] == x:
                count += 1
        print(count)
        
    elif choice == 7:
        pos = int(input())
        val = int(input())
        if 0 <= pos <= n:
            arr.insert(pos, val)
            n += 1
            
    elif choice == 8:
        break