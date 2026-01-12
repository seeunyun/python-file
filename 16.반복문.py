#반복문
""" for 변수 in 반복횟수/범위 :
    명령블록1
    명령블록2
    명령블록3 """

#숫자를 반환받는 for문
""" for i in range(5): # 0 1 2 3 4 - 0부터 시작
    print(i) """

#문자 자체를 반복하는 for문
""" for i in range(5):
    print("안녕하세요")

for i in range(5):
    print(f"{i+1}위입니다.")

for i in range(1,6): #1 2 3 4 5 (start, end) end는 실질적으로 보지 못하는 값. end값 전까지만
    print(f"{i}위입니다.") """

""" for i in range(3,6):
    print(i*100, end="")

for i in range(3,6):
    print(f"{i}00", end="") """

""" for i in range(1,6,2): #(start, end, step)
    print(i) """

#step 3의 배수
#step 사용하지 않고, if를 사용한 3의 배수

for i in range(3,100,3):
    print(i)

for i in range(1,100):
    if i % 3 == 0:
        print(i)