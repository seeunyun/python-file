import random

kor = ["분식", "국밥", "칼국수", "설렁탕", "찌개", "도시락", "백반", "닭갈비", "막국수", "쭈꾸미"]
jap = ["초밥", "우동", "돈카츠", "소바", "카레", "라멘", "함바그", "텐동", "돈부리", "샤브샤브"]
west = ["피자", "버거", "파스타", "핫도그", "샌드위치" ]
etc = ["중식", "베트남", "멕시칸", "타이"]

while True:
    
    while True:
        food = []
        food.extend(kor+jap+west+etc)
        food_all = [kor, jap, west, etc]

        print("1. 카테고리 고르기 2. 전체 랜덤 뽑기 3. 메뉴 전체보기 4. 관리자모드")
        a = int(input("선택하세요 : "))

        if a == 1 :
            print("카테고리를 골라주세요")
            print("1. 한식 2. 일식 3. 양식 4. 기타")
            b = int(input("선택하세요 : "))

            if b == 1 :
                k = random.choice(kor)
                print(kor[k])
            
            elif b == 2:
                j = random.choice(jap)
                print(jap[j])
            
            elif b == 3:
                w = random.choice(west)
                print(west[w])
            
            elif b == 4:
                e = random.choice(etc)
                print(etc[e])
            
            break
        
        elif a == 2 :
            food_rand = random.choice(food)
            print(food_rand)
            break
        
        elif a == 3 :           
            for n in food:
                print(n)

        elif a == 4 :
            print("1. 새 메뉴 추가하기 2. 준비 중 3. 준비 중")
            s = int(input("선택하세요 : "))
            
            if s == 1 :
                new_food = input("새로운 메뉴명을 입력해주세요. :")
                
                if new_food in food:
                    print("이미 존재하는 메뉴입니다.")
                    break
                
                else:
                    print("추가될 카테고리를 고르세요.")
                    print("1. 한식 2. 일식 3. 양식 4. 기타")
                    q = int(input("선택하세요 : "))

                    for i in range(1,5):
                        if i == q :
                            food_all[i-1].extend([new_food])

                    print(food_all)
                    break