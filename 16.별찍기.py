#for문은 무조건 1개만

a = int(input("몇 층 찍으실 건가요? : "))
for i in range(1,a+1):
    print(i*"*")

a = int(input("몇 층 찍으실 건가요? : "))
for i in range(0, a+1):
    print(" "*i+"*"*(a-i)) 

""" n = int(input("몇 층 찍으실 건가요? : "))
for i in range(n, 0, -1):
    print(" "*(n-i) + "*"*i) """
    
    
""" for i in range(5,0,-1):
    print("*"*i) """

a = int(input("몇 층 찍으실 건가요? : "))
for i in range(1, a+1):
    print(" "*(a-i)+"*"*(i)+"*"*(i-1))