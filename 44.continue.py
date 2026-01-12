while True:
    s = input("정수를 입력하면 확정됩니다: ")

    try:
        num = int(s)
        break                 
    except:
        print("정수만 입력하세요!")
        continue

print("확정된 값:", num)

import random
import time

print("3")
time.sleep(1)
print("2")
time.sleep(1)
print("1")
time.sleep(1)

answer = random.randint(1,2)
while True:
    s = input("숫자 입력(종료 q): ")
    if s == "q":
        break                 # 게임 종료
    try:
        guess = int(s)
    except:
        print("숫자만 입력!")
        continue              # 잘못 입력 → 다시 입력
    # 여기부터는 정상 숫자만 들어온 상태
    if guess < answer:
        print("UP")
    elif guess > answer:
        print("DOWN")
    else:
        print("정답!")
        break                 # 정답이면 반복 끝(게임 끝)