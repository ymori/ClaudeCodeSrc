def calculate_bmi(weight, height):
    return weight / (height ** 2)


def judge_bmi(bmi):
    if bmi < 18.5:
        return "低体重"
    elif bmi < 25.0:
        return "普通体重"
    elif bmi < 30.0:
        return "肥満（1度）"
    elif bmi < 35.0:
        return "肥満（2度）"
    elif bmi < 40.0:
        return "肥満（3度）"
    else:
        return "肥満（4度）"


def main():
    print("=" * 30)
    print("　　BMI計算プログラム　　")
    print("=" * 30)

    while True:
        try:
            weight = float(input("\n体重を入力してください（kg）: "))
            height = float(input("身長を入力してください（cm）: "))

            if weight <= 0 or height <= 0:
                print("正の値を入力してください。")
                continue

            height_m = height / 100
            bmi = calculate_bmi(weight, height_m)
            result = judge_bmi(bmi)

            print(f"\nBMI: {bmi:.1f}")
            print(f"判定: {result}")

            again = input("\nもう一度計算しますか？ (y/n): ").strip().lower()
            if again != "y":
                print("\nプログラムを終了します。\n")
                break

        except ValueError:
            print("数値を入力してください。")


if __name__ == "__main__":
    main()
