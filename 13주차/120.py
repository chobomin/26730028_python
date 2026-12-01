fruit = {"봄" : "딸기", "여름" : "토마토", "가을" : "사과"}
a=input("제가좋아하는계절은: ")
if a in fruit.values():
    print("정답입니다.")
else:
    print("오답입니다.")
