import random
import time

FORTUNES = {
    "大吉": {
        "総合": "最高の運気！何事も積極的に挑戦しよう。",
        "恋愛": "素敵な出会いや進展が期待できる。",
        "仕事": "努力が実を結び、大きな成果が得られる。",
        "健康": "心身ともに絶好調。この調子を維持しよう。",
    },
    "中吉": {
        "総合": "運気は好調。着実に前進できるとき。",
        "恋愛": "相手への思いやりが関係を深める。",
        "仕事": "コツコツと積み重ねた努力が評価される。",
        "健康": "バランスの取れた生活が吉。",
    },
    "小吉": {
        "総合": "小さな幸運が積み重なる穏やかな運勢。",
        "恋愛": "焦らずゆっくり距離を縮めよう。",
        "仕事": "地道な作業が後に大きな成果を生む。",
        "健康": "無理をせず体の声を聞くことが大切。",
    },
    "吉": {
        "総合": "まずまずの運気。油断せず丁寧に行動しよう。",
        "恋愛": "素直な気持ちを伝えることが大切。",
        "仕事": "チームワークを大切にすると道が開ける。",
        "健康": "適度な休息を取ることを忘れずに。",
    },
    "末吉": {
        "総合": "今は準備の時。焦らず機を待とう。",
        "恋愛": "今は自分磨きに集中するのがよい。",
        "仕事": "失敗を恐れず、学びの姿勢を大切に。",
        "健康": "睡眠をしっかり取ることが回復の鍵。",
    },
    "凶": {
        "総合": "慎重な行動が求められるとき。焦りは禁物。",
        "恋愛": "誤解が生じやすい。言葉を選んで。",
        "仕事": "ミスに注意。確認作業を丁寧に行おう。",
        "健康": "疲れが出やすい。無理は避けること。",
    },
    "大凶": {
        "総合": "試練の時期。しかし乗り越えた先に光がある。",
        "恋愛": "焦らず、まず自分自身を大切にしよう。",
        "仕事": "慎重に、一歩一歩確実に進もう。",
        "健康": "体調管理に細心の注意を払うこと。",
    },
}

FORTUNE_WEIGHTS = [10, 15, 15, 20, 15, 15, 10]
FORTUNE_NAMES = list(FORTUNES.keys())


def draw_fortune():
    return random.choices(FORTUNE_NAMES, weights=FORTUNE_WEIGHTS, k=1)[0]


def display_result(name, details):
    print("\n　　　　　　　　　　　")
    print("　　 ＿＿＿＿＿＿＿　　")
    print("　　|　　　　　　　|　　")
    print(f"　　|　　{name}　　|　　")
    print("　　|＿＿＿＿＿＿＿|　　")
    print()
    for category, message in details.items():
        print(f"  【{category}運】{message}")
    print()


def main():
    print("=" * 40)
    print("　　　　おみくじ　　　　")
    print("=" * 40)

    while True:
        input("\nEnterキーを押しておみくじを引く...")
        print("\nくじを引いています", end="", flush=True)
        for _ in range(3):
            time.sleep(0.4)
            print(".", end="", flush=True)
        print()

        name = draw_fortune()
        display_result(name, FORTUNES[name])

        answer = input("もう一度引きますか？ (y/n): ").strip().lower()
        if answer != "y":
            print("\nまたのお参りをお待ちしております。\n")
            break


if __name__ == "__main__":
    main()
