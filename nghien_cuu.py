
import sys


def recursive_call(n):
    if n == 0:
        return 0

    return recursive_call(n - 1) + 1


def can_run(n):
    try:
        recursive_call(n)
        return True
    except RecursionError:
        return False


def find_max_depth(limit):
    low = 0
    high = limit + 100

    while low + 1 < high:
        middle = (low + high) // 2

        if can_run(middle):
            low = middle
        else:
            high = middle

    return low


print("Phiên bản Python:", sys.version)
print("Giới hạn đệ quy:", sys.getrecursionlimit())

default_limit = sys.getrecursionlimit()
default_depth = find_max_depth(default_limit)

print("Độ sâu chạy được với giới hạn mặc định:", default_depth)

sys.setrecursionlimit(5000)

new_limit = sys.getrecursionlimit()
new_depth = find_max_depth(new_limit)

print("Giới hạn mới:", new_limit)
print("Độ sâu chạy được với giới hạn 5000:", new_depth)
