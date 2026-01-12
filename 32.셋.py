# 셋 set
# 생성 / 출력 (중복 제거 + 순서 없음)

s = {10, 20, 20, 30}
print(s)

names = ["민수", "철수", "민수", "영희"]
unique = set(names)
print(unique)

# a = list((10,20,30))

s.add(40)

# 여러 값 추가 - update()
s. update([10, 20, 30, 50])

# 값 삭제 1 - remove()
s.remove(30) # 없는 값을 삭제할 수는 없음

# 값 삭제 2 - discard()
s.discard(99) # 없으면 그냥 무시

# 값 삭제 3 - pop() 임의의 값을 삭제 후 반환
x = s.pop()
print(x)

# 전체 삭제 - clear()
""" s.clear()
print(s) """

print(20 in s) # 제일 연산 빠름

# 집합 연산
a = {1, 2, 3}
b = {3, 4, 5}
print(a | b) # 합집합   or
print(a & b) # 교집합   and
print(a - b) # 차집합   not
print(a ^ b) # 대칭차집합   xor

# {1, 2, 3, 4, 5}
# {3}
# {1, 2} - a에서 b 날리기
# {1, 2, 4, 5} - 교집합 날리기

# if a > 5 | b < 5: - 사용을 할 수는 있는데, 값이 때때로 달라져서 굳이 이렇게는 사용하지 않음.
print("" or "문자") # 앞이 비어있으면 뒤를 선택
print("문" or "문자") # 앞이 있으면 앞을 선택
print(0 and 999) # 앞이 False면 앞을 반환
print(10 and 999) # 앞이 True면 뒤를 반환

# 좌석 배치 변경 전 / 후
before = {("A",1),("A",2),("B",1)}
after = {("A",1),("B",1),("B",2)}

print("공통 좌석 :", before & after)
print("사라진 좌석 :", before - after)
print("추가된 좌석 :", after - before)
print("공통 좌석 :", before ^ after)