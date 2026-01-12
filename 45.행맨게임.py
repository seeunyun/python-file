fruit = ["apple","banana","orange","grape","strawberry","blueberry","pineapple","mango","peach","pear","watermelon",
    "melon","kiwi","cherry","lemon","lime","pomegranate","papaya","plum","apricot"]
animal = ["elephant","giraffe","tiger","lion","zebra","kangaroo","penguin","dolphin","whale","shark","octopus",
    "crocodile","hippopotamus","rhinoceros","cheetah","chimpanzee","koala","panda","eagle","owl"]
country = [ "south korea","japan","china","thailand","vietnam","singapore","india","australia","canada","mexico",
    "brazil","argentina","france","germany","italy","spain","united kingdom","netherlands","sweden","turkey"]

def game(category,rank) :

    import random

    while True :
        print("1. 쉬움 2. 보통 3. 어려움")
        dif = int(input("선택하세요. : "))

        if dif == 1 :
            mult = 3
            print("\n난이도 : 쉬움")
            print(f"목숨의 갯수는 <정답 자릿수 X {mult}>입니다.")
            print("예 : p y t h o n (= 목숨 12개)")

        elif dif == 2 :
            mult = 2
            print("\n난이도 : 보통")
            print(f"목숨의 갯수는 <정답 자릿수 X {mult}>입니다.")
            print("예 : p y t h o n (= 목숨 12개)")

        elif dif == 3 :
            mult = 1
            print("\n난이도 : 어려움")
            print(f"목숨의 갯수는 <정답 자릿수 X {mult}>입니다.")
            print("예 : p y t h o n (= 목숨 12개)")
            
        # 단어 준비
        ans = random.choice(category)

        # 단어 - 문자 리스트
        ans_list = []
        ans_list.extend(ans)
        display = ["_"] * len(ans)

        # 사용자 초기값
        lives = len(ans) * mult
        count = 0
        used_let = []
        
        # 정답 입력란

        while True :
            
            print("\n[단어]", " ".join(display))
            print("[남은 목숨]", lives)
            print("[시도한 글자]", ", ".join(used_let))

            guess = input("알파벳을 맞혀보세요 : ").lower()
            used_let.append(guess)

            try :
                if guess in ans_list :
                    for i in range(len(ans_list)):
                        if ans_list[i] == guess :
                            display[i] = guess
                
                elif guess not in ans_list :
                    lives -= 1
                    if guess not in used_let():
                        used_let.append(guess)

            except :
                if len(guess) != 1 or not guess.isalpha() :
                    print("알파벳 하나만 입력하세요.")
                    continue

                if guess in used_let :
                    print("이미 입력한 글자입니다.")
                    continue

                if guess.upper() == False or guess.lower() == False:
                    print("다른 언어를 입력하셨습니다.")
                    print("알파벳을 입력해야합니다.")

            else :
                count += 1
            
            if lives == 0 :
                print("목숨을 모두 사용하셨습니다.")
                print(f"정답 = {ans}")
                break

            if "_" not in display:
                print("정답입니다.")

                name = input("이름을 입력하세요. : ")
                rank.append([count, name.strip(), dif])
                break

def menu1(rank) :
    print("\n단어 카테고리 : 1. 과일 2. 동물 3. 나라 이름")
    cate = int(input("선택하세요 : "))

    while True :

        if cate == 1 :
            print("\n<과일> 카테고리 선택하셨습니다.")
            game(fruit,rank)

            retry = input("다시 도전? Y / N : ")
            if retry.upper() == "Y" :
                continue
            elif retry.upper() == "N" :
                break

        elif cate == 2 :
            print("\n<동물> 카테고리 선택하셨습니다.")
            game(animal,rank)
            break

        elif cate == 3 :
            print("\n<나라이름> 카테고리 선택하셨습니다.")
            game(country,rank)
            break

        else :
            print("잘못 선택하셨습니다.")
            break

def menu2(rank) :
    print("\n명예의 전당\n")

    rank.sort()
    top = rank[:5]
    for i in range(len(top)):
        if top[i][2] == 1 :
            top[i][2] = "쉬움"

        elif top[i][2] == 2 :
            top[i][2] = "보통"

        elif top [i][3] == 3 :
            top[i][3] = "어려움"

        print(f"{i+1}위) {top[i][1]} - {top[i][0]}회 (난이도 : {top[i][2]})")

def menu4(rank) :
    print("\n관리자 모드\n")
        
    pw_count = 0

    while True:
        
        pw = int(input("관리자 모드를 실행하려면 비밀번호를 입력하세요. : "))
        pw_count += 1

        if pw == 1234:
            print("\n1. 기록 삭제 2. 준비 중입니다. ")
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

import os

filename = "hangman_record.txt"

if not os.path.exists(filename):
    f = open(filename, "w", encoding = "utf-8")
    f.close()

rank = []

f = open(filename, "r", encoding="utf-8")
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

while True :
    
    print("1. 게임 시작 2. 랭킹 보기 3. 규칙 보기(help) 4. 관리자 모드 5. 종료")
    sel = int(input("선택하세요 : "))

    if sel == 1 :
        menu1(rank)

    elif sel == 2 :
        menu2(rank)

    elif sel == 3 :
        print("\n규칙 보기 (HELP)\n")

    elif sel == 4 :
        menu4(rank)

    elif sel == 5:
        print("게임을 종료합니다.")
        break
    
    else :
        print("잘못 입력하셨습니다.")

