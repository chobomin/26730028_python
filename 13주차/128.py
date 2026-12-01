a = input("주민등록번호: ")
b = int(a[8:10])
if b >= 0 and b <= 8:
    print("서울")
else:
    print("서울이 아닙니다.")
