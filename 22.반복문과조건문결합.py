""" num = 0
while num <= 10:
    if num % 2 == 0:
        print(num)
    num += 1 """

print("5의 배수를 찾겠습니다.")

for i in range(1,101):
    if i % 5 == 0:
        print(i)