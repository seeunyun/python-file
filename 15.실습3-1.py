p= "오늘 점심은..."
잔액 = int(input("잔액을 입력하세요 : "))
if 잔액 >= 20000:
    print(f"지갑에 {잔액}원이 있습니다.")
    print(f"{p} 치킨이다!")
elif 잔액 >= 10000:
    print(f"지갑에 {잔액}원이 있습니다.")
    print(f"{p} 떡볶이다!")
else:
    print(f"{p} 굶는다!")

# print(t, "치킨이다!")도 가능
    