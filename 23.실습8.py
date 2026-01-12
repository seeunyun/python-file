# 내장 / 외장 라이브러리
# 내장 : 파이썬 다운로드 시 딸려오는 라이브러리
# 외장 : 사용하는 범위가 나뉘는 라이브러리 - 설치해서 사용

""" import random # 내장 라이브러리
a = random.randint(1,100) # 1부터 100까지 정수값 반환
print(a) """

# 업 앤 다운 게임

while True:
    a = int(input("게임을 시작하시겠습니까? 예 = 1 / 아니오 = 2 "))
    count = 1
    import random
    num = random.randint(1,100)
    if a == 1 :
        while True:
            ans = int(input("1부터 100 중에 번호를 뽑아주세요. : "))
            print(f"뽑으신 번호는 {ans}입니다.")
            count += 1
            if num == ans:
                print(f"정답입니다! 정답까지 시도횟수는 {count}입니다.")
                print("시작화면으로 돌아갑니다.")
                break
            elif num > ans:
                print("UP!")
            elif num < ans:
                print("DOWN!")
    else :
        print("게임을 종료합니다.")
        break