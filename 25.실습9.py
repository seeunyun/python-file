import random
rank = []

while True:
    
    print("1) 게임 시작 2) 랭킹 보기 3) 도움말 4) 관리자 모드 5) 게임 종료")
    
    mode = int(input("번호를 선택하세요. : "))

    if mode == 1:

        print("게임을 시작합니다.")
        print("난이도를 선택하세요." \
        " a. 쉬움 1-50" \
        " b. 보통 1-100" \
        " c. 어려움 1-500")
        dif = input("난이도 : ")

        if dif == "a":

            while True:
                count = 0
                num_a = random.randint(1,50)
                
                while True:
                    count += 1
                    
                    ans_a = int(input("1부터 50 중에서 번호를 뽑아주세요. : "))
                    print(f"뽑으신 번호는 {ans_a}입니다.")

                    if num_a == ans_a:
                        print(f"정답입니다! 시도횟수는 {count}입니다.")
                        name_input = input("이름을 입력하세요. : ")
                        rank.append([count, name_input])
                        break

                    elif num_a > ans_a:
                        print("UP!")

                    elif num_a < ans_a:
                        print("DOWN!")

                    h = count % 5

                    if h == 0:
                        hint = input("힌트를 보시겠습니까? Y / N : ")
                            
                        if hint == "Y" :
                            print("a. 범위 절반으로 줄이기 b. 짝수 / 홀수 힌트 c. 10단위 힌트")
                            hint_select = input("a / b / c : ")

                            if hint_select == "a":
                                if num_a >= 25:
                                        print("25부터 50의 값입니다.")
                                else:
                                        print("1부터 24의 값입니다.")

                            elif hint_select == "b":
                                if num_a % 2 == 0:
                                        print("짝수입니다.")
                                else :
                                        print("홀수입니다.")

                            elif hint_select == "c":
                                a = num_a // 10
                                for i in range(1,6):
                                    if a == i:
                                        print(f"십의 자리는 {i}입니다.")
                
                retry = input("다시 도전? Y / N : ")
                if retry == "N":
                    break

        elif dif == "b":
           
           while True:
                count = 0
                num_b = random.randint(1,100)
                
                while True:
                    count += 1
                    
                    ans_b = int(input("1부터 100 중에서 번호를 뽑아주세요. : "))
                    print(f"뽑으신 번호는 {ans_b}입니다.")

                    if num_b == ans_b:
                        print(f"정답입니다! 시도횟수는 {count}입니다.")
                        name_input = input("이름을 입력하세요. : ")
                        rank.append([count, name_input])
                        break

                    elif num_b > ans_b:
                        print("UP!")

                    elif num_b < ans_b:
                        print("DOWN!")

                    h = count % 5

                    if h == 0:
                        hint = input("힌트를 보시겠습니까? Y / N : ")
                            
                        if hint == "Y" :
                            print("a. 범위 절반으로 줄이기 b. 짝수 / 홀수 힌트 c. 10단위 힌트")
                            hint_select = input("a / b / c : ")

                            if hint_select == "a":
                                if num_b >= 50:
                                    print("50부터 100의 값입니다.")
                                else:
                                    print("1부터 49의 값입니다.")

                            elif hint_select == "b":
                                if num_b % 2 == 0:
                                    print("짝수입니다.")
                                else :
                                    print("홀수입니다.")

                            elif hint_select == "c":
                                a = num_b // 10
                                for i in range(1,11):
                                    if a == i:
                                        print(f"십의 자리는 {i}입니다.")
                    
                retry = input("다시 도전? Y / N : ")
                if retry == "N":
                    break

        elif dif == "c":
            
            while True:
                count = 0
                num_c = random.randint(1,500)
                
                while True:
                    count += 1
                    
                    ans_c = int(input("1부터 500 중에서 번호를 뽑아주세요. : "))
                    print(f"뽑으신 번호는 {ans_c}입니다.")

                    if num_c == ans_c:
                        print(f"정답입니다! 시도횟수는 {count}입니다.")
                        name_input = input("이름을 입력하세요. : ")
                        rank.append([count, name_input])
                        break

                    elif num_c > ans_c:
                        print("UP!")
                    
                    elif num_c < ans_c:
                        print("DOWN!")
                    
                    h = count % 5

                    if h == 0:
                        hint = input("힌트를 보시겠습니까? Y / N : ")

                        if hint == "Y" :
                            print("a. 범위 절반으로 줄이기 b. 짝수 / 홀수 힌트 c. 100단위 힌트")
                            hint_select = input("a / b / c : ")

                            if hint_select == "a":
                                if num_c >= 250:
                                    print("250부터 500의 값입니다.")
                                else:
                                    print("1부터 249의 값입니다.")

                            elif hint_select == "b":
                                if num_c % 2 == 0:
                                    print("짝수입니다.")
                                else :
                                    print("홀수입니다.")

                            elif hint_select == "c":
                                a = num_c // 100
                                for i in range(1,6):
                                    if a == i:
                                        print(f"백의 자리는 {i}입니다.")

                retry = input("다시 도전? Y / N : ")
                if retry == "N":
                    break
        
        else :
            print("잘못 고르셨습니다. 난이도 a, b, c 중에서 골라주세요.")

    elif mode == 2:
        print("명예의 전당" \
        "")
        rank.sort()

        if len(rank) <= 5 :
            for i in range(len(rank)):
                print(f"{i+1}위 {rank[i][1]} {rank[i][0]}회")

        else :
            for i in range(4):
                print(f"{i+1}위 {rank[i][1]} {rank[i][0]}회")

    elif mode == 3:
        print("도움말")

    elif mode == 4:
        print("관리자 모드")
        
        pw_count = 0

        while True:
            
            pw = int(input("관리자 모드를 실행하려면 비밀번호를 입력하세요. : "))
            pw_count += 1

            if pw == 1234:
                print("1. 기록 삭제")
                a = int(input("선택하세요 : "))

                if a == 1:
                    rank.clear()
                    print("기록을 초기화합니다.")
                    break

            else:
                print(f"비밀번호가 틀렸습니다. ({pw_count}회 오류)")
                
                if pw_count == 5:
                    print("5회 오류로 게임을 종료합니다.")
                    quit()

    elif mode == 5:
        print("게임을 종료합니다.")
        break