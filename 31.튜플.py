# 튜플
# ()

t = (10, 20, 30) # 튜플 - 대괄호는 리스트
print(t)

t2 = 10, 20, 30 
print(type(t2))

# tuple = 소괄호를 쓰지 않아도 되지만 확실하게 하기 위해 소괄호를 쓰는 것이 좋다.
# 값이 하나일 때

t3 = (10,)
print(t[0], t[1], t[2])

""" t[0] = 30 """ # Error 불변 자료형
# 박물관 안에 전시된 전시품
# 고정된 채로 사용

# 반복문
for x in t :
    print(x, end = " ")

# 슬라이싱 : 리스트와 동일
print(t[1:4])
print(t[1:])

# 튜플 메서드

# count()
print(t.count(20)) # 20이 몇 개 있니?

# index()
print(t.index(20)) # 20이 어디에 있니?

t = (10, 20, 30)
a, b, c = t
print(a, b, c)

# 값 교환
x, y = 1, 2
x, y = y, x