# 사용자 정의 함수 def

def show_students():
    print("학생 목록 출력")
    print("kim - 90점")
    print("lee - 80점")

show_students()
show_students()

# 조건
# 1. 2번 이상 반복이 된다.
# 2. while / if 구조 자체가 반복이 된다.
# 3. 한 함수가 입력 / 처리 / 출력 -> 나누기
# 4. 한번 고치면 여러 곳을 고쳐야 한다.

""" def 함수이름(매개변수):
    실행할 코드 """

def add(a, b): # a b는 매개변수
    return a + b # 연산을 하고, 가지고 있는다. -> 반환(돌려준다)

print(add(3,4)) # 3과 4는 인자(인수)
print(add(23,34))

def s(a, b = "안녕하세요"): # a b는 매개변수
    print(b, a) # 연산을 하고, 가지고 있는다. -> 반환(돌려준다)

# 가변인자
def total(*args): # a b는 매개변수
    print(args) # 연산을 하고, 가지고 있는다. -> 반환(돌려준다)

total(1,2,3,4) # 튜플 - 변하지 않는

def sum_all(*nums):
    total = 0
    for n in nums:
        total += n
    return total

print(sum_all(1,2,3,4,5))

# 가변 딕셔너리
def show_info(**kwargs):
    print(kwargs)

def show_info(**info):
    for k,v in info.items():
        print(k, ":", v)

show_info(name = "kim", score = [80,90], grade = "c")

def example(a, *args, **kwargs):
    print(a)
    print(args)
    print(kwargs)

example(1, 2, 3, 4, name = "윤세은")

a = 나이를
b = 이름을
c = 생년월일

# 업앤다운 -> 로또번호 -> 가위바위보
# 업앤다운 - 게임만 def game()
game()
if a = "1"
게임 - game()

# 제 코드 괜찮나요...?
# 어떤 걸 먼저 해야하나요?
# 뼈대 -> 핵심 기능 -> 테스트 -> 리팩토링
# 뼈대 : 1번 게임 시작 / 2번 게임 종료
# 옵션 -> input "1" / 1 -> 문자 -> /숫자
# 핵심 기능 : 게임을 만든다.
# 핵심 기능 -> 뼈대
# 테스트 -> 문제 찬기
# 리팩토링(결과는 같은데... 구조나 함수 묶기)
# 메뉴
# 입력 -> 게임 -> 출력
# 출력 -> 정답입니다. 3이였고, 시도횟수는 __이었습니다.
# 테스트 -> 문자 / 숫자 예외 다른 방식이 있을까? else?
# 리팩토링
# main.py / print.py / test.py / ...

main()
game()

# return 이후는 출력하지 않음
