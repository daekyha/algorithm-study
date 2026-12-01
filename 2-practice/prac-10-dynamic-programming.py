# lec 1116 - coin 최소 개수 거스름돈 (Bottom-up)
# 2원, 5원짜리 동전으로 구성.
# 각 수량은 무제한이라고 가정.


def change(money):
    if money <= 5:
        if money == 2 or money == 5:
            return 1
        elif money == 4:
            return 2
        else:
            return -1

    coin = [0] * (money + 1)
    coin[1] = -1
    coin[2] = 1
    coin[3] = -1
    coin[4] = 2
    coin[5] = 1

    for i in range(6, money + 1):
        if coin[i - 2] == -1 and coin[i - 5] == -1:
            coin[i] = -1
        elif coin[i - 2] == -1:
            coin[i] = coin[i - 5] + 1
        elif coin[i - 5] == -1:
            coin[i] = coin[i - 2] + 1
        else:
            coin[i] = min(coin[i - 2], coin[i - 5]) + 1

    return coin[money]


def print_coin(money):
    result = change(money)
    if result == -1:
        print(f"[{money}] 원 거스름 불가.")
    else:
        print(f"[{money}] 원의 거스름돈 개수 = {result}")


print_coin(30)
print_coin(8)
print_coin(14)
print_coin(27)
print_coin(19)
print_coin(41)
