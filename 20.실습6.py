# while문을 사용해서
# 1을 누르면 "게임 시작"
# 2를 누르면 "게임 종료"

""" a = int(input("1. 게임 시작 / 2. 게임 종료 "))
while True :
    if a == 1 :
        print("게임 시작")
        a = int(input("1. 게임 시작 / 2. 게임 종료 "))
    elif a == 2 :
        print("게임 종료")
        break """

while True :
    a = int(input("1. 게임 시작 / 2. 게임 종료 "))
    if a == 1 :
        print("게임 시작")
    elif a == 2 :
        print("게임 종료")
        break