# 리스트 1차원 2차원
# 딕셔너리

""" person = {"name1" : "홍길동", "age" : 22, "s" : [1, 2, 3]}
print(person)
print(person["name1"])
print(type(person["s"])) """

[22, 2000, 170]
# 나이, 학번, 키

student = {"name" : "홍길동", "age" : 20, "height" : 150}
print("이름 :", student["name"])

student["name1"] = "윤세은" # 변경하거나 추가할 때 사용. 있으면 변경, 다르면 새로 추가
student["age"] = 28
print(student)

for k in student:
    print(k)
    print(student[k])

# 여러 학생 정보 관리
students = [
    {"name" : "민수", "score" : "80"},
    {"name" : "성민", "score" : "70"},
    {"name" : "은혁", "score" : "75"},
]


""" for s in students:
    print(s["name"], s["score"])

total = 0
for s in students:
    total += s["score"]

print("평균 점수 :", total/len(students))

student = {"name" : "홍길동", "age" : 20, "grade" : 3}
if student["grade"] >= 3:
    student["result"] = "우수 학생"

else:
    student["result"] = "보통 학생"

print(student) """

# keys / values / items 자주 사용

student = {"name" : "홍길동", "age" : 20, "grade" : 3}
print(student.keys())
print(student.values())
print(student.items())

for k, v in student.items(): #('name1', '김병철')
    print(k,v)

# 딕셔너리 메서드

# 값을 가져오기
print(student.get("age")) 
print(student.get("name1"))

# 값 추가 / 갱신
print(student.update({"age" : 30, "city" : "seoul"}))
print(student)

# 값 삭제 1
a = student.pop("city")
print(a)
print(student)

# 값 삭제 2 - 완전 삭제
del student["name"]
print(student)

# 마지막 요소 삭제 - popitem()
k, v = student.popitem()
print(k, v)
print(student)

# 전체 삭제 clear
student.clear()
print(student)
print(len(student)) # 정수로 변환

# 포함여부 (키 기준) in
print("name1" in student)
print("age" in student)
print("홍길동" in student)
