import random

c = ["가위", "바위", "보"]
c_win = [["가위","보"], ["보", "바위"], ["바위","가위"]]
h_win = [["가위", "바위"], ["바위", "보"], ["보", "가위"]]

while True:
    print("<가위바위보 게임>")
    print("1. 게임 시작 2. 게임 종료")
    a = int(input("선택하세요 : "))

    if a == 1 :
        print("게임을 시작합니다.")
        print("1. 3판 2선승제 2. 단판 승부 3. 묵찌빠 ")
        b = int(input("선택하세요 : "))

        if b == 1 :
            print("3판 2선승제를 시작합니다.")

            c_count = 0
            h_count = 0

            while True:

                if c_count == 2 or h_count == 2:
                    if c_count == 2:
                        print("컴퓨터가 먼저 이겼습니다.")
                        break
                    elif h_count == 2:
                        print("사용자가 먼저 이겼습니다.")
                        break

                else:
                    c_set = random.choice(c)
                    h_set = input("가위 / 바위 / 보 : ")
                    set = [c_set, h_set]

                    if set in c_win:
                        print(f"컴퓨터 : {c_set}")
                        print("컴퓨터 승!")
                        c_count += 1
                        print(f"컴퓨터 : {c_count}승 / 사용자 : {h_count}승")

                    elif set in h_win:
                        print(f"컴퓨터 : {c_set}")
                        print("사용자 승!")
                        h_count += 1
                        print(f"컴퓨터 : {c_count}승 / 사용자 : {h_count}승")

                    else :
                        print("비겼습니다.")
                        print(f"컴퓨터 : {c_count}승 / 사용자 : {h_count}승")

        elif b == 2 :
            print("단판 승부 시작합니다.")

            while True:
                c_set = random.choice(c)
                h_set = input("가위 / 바위 / 보 : ")
                set = [c_set, h_set]

                if set in c_win:
                    print(f"컴퓨터 : {c_set}")
                    print("컴퓨터 승!")
                    break

                elif set in h_win:
                    print(f"컴퓨터 : {c_set}")
                    print("사용자 승!")
                    break

                else :
                    print("비겼습니다.")

        elif b == 3 :
            print("묵찌빠 시작합니다.")

            while True:                
                print("ROUND 1")
                
                c_set1 = random.choice(c)
                h_set1 = input("가위 / 바위 / 보 : ")
                set1 = [c_set1, h_set1]

                if set1 in c_win:
                    print(f"컴퓨터 : {c_set1}")

                    while True :
                        print("ROUND 2")
                        c_set2 = random.choice(c)
                        h_set2 = input("가위 / 바위 / 보 : ")
                        set2 = [c_set2, h_set2]

                        if c_set2 == h_set2:
                            print(f"컴퓨터 : {c_set2}")
                            print("컴퓨터 승!")
                            break

                        else:
                            print(f"컴퓨터 : {c_set2}")
                            print("다시")

                elif set1 in h_win:
                    print(f"컴퓨터 : {c_set1}")

                    while True :
                        print("ROUND 2")
                        c_set2 = random.choice(c)
                        h_set2 = input("가위 / 바위 / 보 : ")
                        set2 = [c_set2, h_set2]

                        if c_set2 == h_set2:
                            print(f"컴퓨터 : {c_set2}")
                            print("사용자 승!")
                            break

                        else:
                            print(f"컴퓨터 : {c_set2}")
                            print("다시")

                else:
                    print("비겼습니다.")
                break

    elif a == 2 :
        print("게임을 종료합니다.")
        break