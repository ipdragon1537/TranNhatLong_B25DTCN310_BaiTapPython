string_input = input("Nhập ký tự:")
if string_input == "":
    print("Không có ký tự")
arr = string_input.split()
is_number = False
for i in arr:
    if i.isdigit():
        print(i,end = " ")
        is_number = True
if not is_number:
    print("Ko có ký tự số!")
