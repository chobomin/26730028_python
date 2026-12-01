a = input("우편번호: ")

if a[2] in ["0", "1", "2"]:
    print("강북구")
elif a[2] in ["3", "4", "5"]:
    print("도봉구")
else:
    print("노원구")
