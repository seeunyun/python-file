# 중첩 for문
""" for dan in range(2,5):
    print(f"{dan}단")
    for num in range(1,10):
        print(f"{dan} X {num} = {dan * num}") """

#for문이랑 print 같은 줄에 두면 잘림
"""     print(end = " ")
print() """

#중첩별찍기1
""" n = int(input("1번 트리 몇 층 찍을까요? : "))
for i in range(1,n+1):
    for j in range(1,i+1):
        if i == j :
            print("*"*j) """

#중첩별찍기2
""" n = int(input("2번 트리 몇 층 찍을까요? : "))
for i in range(n):
    for j in range(i+1):
        if i == j :
         print(" "*i+"*"*(n-i)) """

#중첩별찍기3 미완
n = int(input("3번 트리 몇 층 찍을까요? : "))
for i in range(1,n+1):
    print(" "*(n-i),end="")
    for j in range(1,i+1):
        print("*",end="")
    print()