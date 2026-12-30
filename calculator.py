VERSION = "1.0"


def calculate(a, op, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b


def main():
    print("계산기", VERSION, "(끝내려면 q)")
    while True:
        text = input("계산식 (예: 3 + 5): ")
        if text == "q":
            break
        a, op, b = text.split()
        print("=", calculate(float(a), op, float(b)))


if __name__ == "__main__":
    main()
