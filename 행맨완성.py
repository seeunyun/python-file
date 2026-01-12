animal = ["elephant","giraffe","tiger","lion","zebra","kangaroo","penguin","dolphin","whale","shark","octopus",
    "crocodile","hippopotamus","rhinoceros","cheetah","chimpanzee","koala","panda","eagle","owl"]
fruit = ["apple","banana","orange","grape","strawberry","blueberry","pineapple","mango","peach","pear","watermelon",
    "melon","kiwi","cherry","lemon","lime","pomegranate","papaya","plum","apricot"]
country = [ "south korea","japan","china","thailand","vietnam","singapore","india","australia","canada","mexico",
    "brazil","argentina","france","germany","italy","spain","united kingdom","netherlands","sweden","turkey"]

def game_easy(category) :

    import random
    
    print("\n난이도 : 쉬움")
    print("목숨의 갯수는 <정답 자릿수 X 2>입니다.")
    print("예 : p y t h o n (= 목숨 12개)")

    # 단어 준비
    ans = random.choice(category)

    # 단어 - 문자 리스트
    ans_list = []
    ans_list.extend(ans)
    display = ["_"] * len(ans)

    # 사용자 초기값
    lives = len(ans) * 2
    count = 0
    used_let = []
    
    # 정답 입력란

    while True :
        
        print("\n[단어]", " ".join(display))
        print("[남은 목숨]", lives)
        print("[시도한 글자]", ", ".join(used_let))

        guess = input("알파벳을 맞혀보세요 : ").lower()

        if len(guess) != 1 or not guess.isalpha() :
            print("알파벳 하나만 입력하세요.")
            continue

        if guess in used_let :
            print("이미 입력한 글자입니다.")
            continue

        used_let.append(guess)

        if guess in ans_list :
            for i in range(len(ans_list)):
                if ans_list[i] == guess :
                    display[i] = guess

        else :
            lives -= 1
            count += 1

        if "_" not in display:
            print("정답입니다.")

            name = input("이름을 입력하세요. : ")
            rank.append([count, name.strip(), dif_select])

            break
        
        if lives == 0 :
            print("목숨을 모두 사용하셨습니다.")
            print(f"정답 = {ans}")
            break

game_easy(animal)