def game(x, y, rank, lines) :

    import random
    
    while True:

        count = 0
        num = random.randint(x,y)

        while True:

            count += 1

            ans = int(input(f"{x}부터 {y} 중에서 번호를 뽑아주세요. : "))
            print(f"뽑으신 번호는 {ans}입니다.")

            if num == ans:
                print(f"정답입니다! 시도횟수는 {count}입니다.")
                name = input("이름을 입력하세요. : ")

                try :
                    rank.append([count, name.strip()])

                except :
                    if name in 몰라 :
                        print("이미 있는 이름입니다.")
                        print("다른 이름을 사용하세요.")
                
                break

            elif num > ans:
                print("UP!")

            elif num < ans:
                print("DOWN!")

            h = count % 5

            if h == 0:
                hint = input("힌트를 보시겠습니까? Y / N : ")

                if hint.upper() == "Y" :
                    print("a. 범위 절반으로 줄이기 b. 짝수 / 홀수 힌트 c. 가장 큰 자릿수 힌트")
                    hint_select = input("a / b / c : ")

                    if hint_select.lower() == "a":
                        if num >= (y/2):
                            print(f"{y/2}부터 {y}의 값입니다.")
                        else:
                            print(f"{x}부터 {(x/2)-1}의 값입니다.")
                    
                    elif hint_select.lower() == "b":
                        if num % 2 == 0:
                            print("짝수입니다.")
                        else :
                            print("홀수입니다.")

                    elif hint_select.lower() == "c":

                        if num // 1000 != 0 :
                            thou = num // 1000 % 10
                            print(f"천의 자리는 {thou}입니다.")

                        elif num // 100 != 0 :
                            hun = num // 100 % 10
                            print(f"백의 자리는 {hun}입니다.")

                        elif num // 10 != 0 :
                            ten = num // 10 % 10
                            print(f"십의 자리는 {ten}입니다.")

        retry = input("다시 도전? Y / N : ")
        if retry.upper() == "N":
            break



def main() :
    import random
    import os

    filename = "UPDOWN_RECORD.txt"

    if not os.path.exists(filename):
        f = open(filename, "w", encoding = "utf-8")
        f.close()

    rank = []

    f = open(filename, "r", encoding="utf-8") # r = 읽기
    lines = f.readlines()
    f.close()

    for line in lines:
        line = line.strip()
        if line == "":
            continue

        parts = line.split(",")
        if len(parts) != 2:
            continue

        count_str = parts[0].strip()
        name = parts[1].strip()

        if count_str.isdigit():
            count = int(count_str)
            rank.append([count, name])

    rank.sort()
    print("\n===== 기존 랭킹 TOP 5 =====")

    if len(rank) == 0:
        print("아직 랭킹 기록이 없습니다.")

    else:
        top = rank[:5]
        for i in range(len(top)):
            print(f"{i+1}위) {top[i][1]} - {top[i][0]}회")

    print("==========================\n")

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

                game(1,50,rank)

            elif dif == "b":

                game(1,100,rank)

            elif dif == "c":
                
                game(1,500,rank)

        elif mode == 2:
            print("명예의 전당\n")
            rank.sort()

            top = rank[:5]
            for i in range(len(top)):
                print(f"{i+1}위) {top[i][1]} - {top[i][0]}회")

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