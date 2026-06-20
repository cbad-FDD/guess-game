import random

print("我想了一个 1 到 100 之间的数，你来猜！")

answer = random.randint(1, 100)
count = 0

while True:
    guess = int(input("请输入你猜的数字："))
    count += 1

    if guess < answer:
        print("太小了，往大了猜。")
    elif guess > answer:
        print("太大了，往小了猜。")
    else:
        print(f"猜对了！答案就是 {answer}，你一共猜了 {count} 次。")
        break