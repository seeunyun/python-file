#구구단
#for문 연산을 위해서 작성하고...
#input을 통해서 몇 단 입력할까요?

a = int(input("몇 단 입력할까요? : "))
for i in range(1,10):
    print(f"{a} X {i} = {a*i}")

a = int(input("몇 단 입력할까요? : "))
for i in range(1,10):
    print(a,"X",i,"=",a*i)

a = int(input("몇 단 입력할까요? : "))
for i in range(10):
    if i > 0:
        print(f"{a} X {i} = {a*i}")