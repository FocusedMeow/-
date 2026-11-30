import random

print("欢迎来到猜数字小游戏!")

n = random.randint(1, 1000)
count = 0

while True:
    a = int(input("请输入一个1000以内的数字: "))
    count += 1

    if a > n:
        print("猜大了")
    elif a < n:
        print("猜小了")
    else:
        print(f"恭喜你猜对了！你一共猜了 {count} 次。")
        break