""" # 자료구조 - 리스트 / 튜플 / 딕셔너리 / 셋
nums = [1, 2, 3] # 리스트 : 순서가 있고, 값을 바꿀 수 있다. 추가되는 값이 뒤에 붙는다.
num = (1,2,3) # 튜플 : 순서가 있지만, 값을 바꿀 수는 없다. 박물관의 전시품처럼 자리가 바뀜.
person = {"name1" : "윤세은","name2" : "홍길동"} # 딕셔너리 : 이름-값(키-값) 사물함 개념
u = {1,2,3} # 셋 : 중복을 허용하지 않는 구조입니다.

# 리스트
nums = [1,2,3] # 인덱스 번호는 순서대로 0 - 1 - 2
print(nums[1]) # 2
print(nums[2]) # 3 - 인덱스 번호

# 인덱스 값 변경
nums[2] = 25
print(nums)
nums2 = [34, 23, 78]
print(nums+nums2)
print(nums*3)
print(type(nums))

# 구조 변경 - 리스트 반복문
for n in nums2:
    print(n*3) # 스칼라값(단일값)으로 순서대로 연산해서 출력

for n in range(len(nums2)): # len = 리스트 안의 갯수를 정수로 바꾼 다음에 출력해줘.
    print(n*3) """

# 리스트 슬라이싱
nums = [10, 20, 30, 40, 50] # 금융데이터일 경우 - 1일차, 2일차, 3일차 ...의 종가로 할 수 있음
print(nums[1:4]) # 인덱스 번호가 1부터 4 되기 전까지 - 1, 2, 3
print(nums[:4]) # for문과 비슷
print(nums[2:])
print(nums[::2]) # 인덱스 번호가 두개씩 건너뛰면서 출력
print(nums[::-1]) # 맨 뒤로 간다. 역순

scores = [70, 75, 65, 43, 14] # -3 -2 -1 0 1 2 3 4
r_scores = scores[-3:]
print(r_scores) # 최근 점수를 받겠다.
[70, 75, 65, 43, 14] # 시간복잡도 공간복잡도

# 리스트 메서드 - 도구, 방법 / 선입선출
# 리스트.메서드()
nums = []
# nums = 0
nums.append("윤세은") # 이름 추가
nums.append(12) # 12 추가
nums.append([10,20])
print(nums)
# 2차원 리스트 ['윤세은', 12, [10, 20]]
# 대괄호 안의 10만 출력하고 싶다면
print(nums[2][0])

nums.insert(0, 20)
print(nums)
nums.extend(["윤세은"])
print(nums)

for s in scores:
    if s >= 75:
        nums.append(s) # 원하는 값 추가
print(nums)

# 삭제 - [20, '윤세은', 12, [10, 20], '윤세은', 75]
nums.remove(20) # 지정 값 삭제
print(nums)

# 삭제2 - pop 인덱스로 삭제 및 반환
last = nums.pop(2) # 휴지통에 보관해놨다가 필요할 때 꺼내쓴다. 저장 후 삭제
nums.pop(3) # 삭제
print(last) # 삭제하는 인덱스
print(nums) # 삭제 후

# 삭제3 - 재사용할 수 없는 상태로 완전 삭제
del nums[0]
print(nums)

# 삭제4 - 기존 데이터 초기화
""" nums.clear()
print(nums) """ #혹은 len

# 리스트 길이 확인 - len
""" print(len(nums)) # 정수 - range(len*)
# 개수 (탐색) - count
print(nums.count(12)) # 12가 몇 개 있니? = 1
# 위치 찾기(탐색) - index
print(nums.index(12)) """

# 순서 정렬 - sort()
nums = [30, 10, 20] # 재할당
nums.sort() # 기본값은 오름차순
nums.sort(reverse=True) # False 오름차순 / True 내림차순
print(nums)

#뒤집기 - reverse()
nums = [30, 10, 20]
nums.reverse() # 최근 값부터
print(nums)