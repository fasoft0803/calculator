VERSION = "2.0"


def calculate(a, op, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise ValueError("0으로 나눌 수 없습니다")
        return a / b
    raise ValueError("모르는 연산자입니다: " + op)


def main():
    print("계산기", VERSION, "(끝내려면 q)")
    while True:
        text = input("계산식 (예: 3 + 5): ")
        if text == "q":    
            break
        parts = text.split()
        if len(parts) != 3:
            print("숫자와 연산자 사이를 띄어 써 주세요")
            continue
        a, op, b = parts
        try:
            print("=", calculate(float(a), op, float(b)))
        except ValueError as error:
            print("오류:", error)


if __name__ == "__main__":
    main()
