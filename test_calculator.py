from calculator import calculate

assert calculate(3, "+", 5) == 8, "더하기가 틀렸습니다"
assert calculate(10, "-", 3) == 7, "빼기가 틀렸습니다"
assert calculate(4, "*", 6) == 24, "곱하기가 틀렸습니다"
assert calculate(8, "/", 2) == 4, "나누기가 틀렸습니다"

try:
    calculate(10, "/", 0)
    assert False, "0으로 나누기를 막지 못했습니다"
except ValueError:
    pass

print("모두 통과")
