# 사용자 정의 함수_추가본
# 재귀 - 문

def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)
    
print(factorial(5))  # 120

""" 5 * factorial(5 - 1)
4 * factorial(4 - 1)
3 * factorial(3 - 1)
2 * factorial(2 - 1)
factorial(1) # return 1 -> 이후 factorial이 모두 1로 바뀜 """

def fibonacci(n):
    if n <= 2:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(5))

