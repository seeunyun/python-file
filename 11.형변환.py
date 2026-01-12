#형 변환
c = 2026
a = int(input("태어난 연도를 입력하세요 : ")) #문자
""" b = input("나이를 입력하세요 : ") #문자
print(a,b) """
print(f"제가 태어난 연도는 {a}년이구요, 제 나이는 {c-a}살입니다.")
# 문자 > 숫자
# int(age) float(age)
# 숫자 > 문자
# age = 20 str(age)

b = str(input("나이를 입력하세요 : "))
print(b)
print("제 나이는", b+"살입니다.")
print(f"제 나이는 {b}살입니다.")

d = float(input("키를 입력하세요 : "))
print(d)
print("제 키는 ", end="")
print(d, end="")
print("cm 입니다")
print(f"제 키는 {d}cm 입니다.")