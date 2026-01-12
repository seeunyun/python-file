import random

h = []

import random

h = []

while True:
    print("1. 추첨 2. 이력 보기 3. 종료")
    menu = int(input("선택하세요 : "))

    if menu == 1:
        num += 1
        print(f"{num}회 로또 번호 추첨")
        
        lotto = []

        while True:
            
            a = random.randint(1, 45)

            if a not in lotto:
                lotto.append(a)
                lotto.sort()
                
            if len(lotto) == 6:
                break

        lotto.sort()

        while True:
            bonus = random.randint(1,45)
            if bonus not in lotto:
                break

        h.append([num, lotto, bonus])
        
        print(f"{num}회 로또 번호 : ", end = "")

        for n in lotto:
            print(n, end = " ")

        print("+ 보너스 : ", end = "")
        print(bonus)

    elif menu == 2:
        print("로또 번호 이력"
        "")
        for i in range(len(h)):
            print(f"{h[i][0]}회 : ", end = "")

            for n in h[i][1]:
                print(n, end = " ")

            print("+ 보너스 : ", end = " ")
            print(h[i][2])

    elif menu == 3:
        break

while True:
    print("1. 추첨 2. 이력 보기 3. 종료")
    menu = int(input("선택하세요 : "))

    if menu == 1:
        num += 1
        print(f"{num}회 로또 번호 추첨")
        
        lotto = []

        while True:
            
            a = random.randint(1, 45)

            if a not in lotto:
                lotto.append(a)
                lotto.sort()
                
            if len(lotto) == 6:
                break

        lotto.sort()

        while True:
            bonus = random.randint(1,45)
            if bonus not in lotto:
                break

        h.append([num, lotto, bonus])
        
        print(f"{num}회 로또 번호 : ", end = "")

        for n in lotto:
            print(n, end = " ")

        print("+ 보너스 : ", end = "")
        print(bonus)

    elif menu == 2:
        print("로또 번호 이력"
        "")
        for i in range(len(h)):
            print(f"{h[i][0]}회 : ", end = "")

            for n in h[i][1]:
                print(n, end = " ")

            print("+ 보너스 : ", end = " ")
            print(h[i][2])

    elif menu == 3:
        break