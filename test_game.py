import random


def play():
    secret = random.randint(1, 100)
    attempts = 0

    print("1〜100の数を当ててください！")

    while True:
        try:
            guess = int(input("あなたの予想: "))
        except ValueError:
            print("数字を入力してください。")
            continue

        attempts += 1

        if guess < secret:
            print("もっと大きい数です。")
        elif guess > secret:
            print("もっと小さい数です。")
        else:
            print(f"正解！{attempts}回で当たりました！")
            break


if __name__ == "__main__":
    play()
