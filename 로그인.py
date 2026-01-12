# 회원가입 프로그램

mem = {}

while True :

    print("1. 회원가입 2. 관리자 모드 3. 시스템 종료")
    select = int(input("선택하세요 : "))

    if select == 1 :

        while True :

            print("ID 조건 : 10자리 이내")
            id = input("ID : ")

            if id in mem :
                
                print("이미 있는 ID 입니다.")
                break

            elif id not in mem and len(id) <= 10 :

                print("사용 가능한 ID입니다.")

                while True :
                    print("PW 조건 : 알파벳과 숫자를 조합해서 10자리 이내")
                    pw = input("PW : ")

                    if len(pw) > 10 :

                        print("10자리 이내여야 합니다.")
                        break

                    if pw.isalpha() == True :

                        print("숫자를 포함해야 합니다.")
                        break

                    if pw.isalnum() == True and len(pw) <= 10 :
                        
                        mem[id] = pw
                        print(f"{id}님 회원가입을 축하합니다.")
                        break
                    
            else :

                print("ID 형식이 올바르지 않습니다.")
                print("다시 시도해주세요.")
                break

    if select == 2 :
        
        print("관리자 모드")
        
        while True :
            pw_count = 1
            admin = input("비밀번호 : ")
            
            if admin == "password123" :

                while True :
                    print("관리자 모드를 실행합니다.")
                    print("1. 회원 전체 보기 2. 로그인 이력 보기 3. 관리자 비밀번호 재설정 4. 관리자 모드 종료")
                    admin_menu = int(input("선택하세요 : "))

                    if admin_menu == 1 :
                            
                        print("회원 전체 보기")
                        print("-" * 40)

                        for k, v in mem.items() :
                            for i in range() :
                                print(f"{i+1}. ID = {k} PW = {v}")

                    elif admin_menu == 2 :
                        dfdf

                    elif admin_menu == 3 :
                        dfdf

                    elif admin_menu == 4 :
                        dfdf

                    else :
                        print("잘못 입력하셨습니다.")
                        break


            else :
                pw_count =+ 1



        

    break