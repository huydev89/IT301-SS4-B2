def total_spending(items):
    total = 0
    for item in items:
        if type(item) == list:
            total += total_spending(item)
        else:
            total += item
    return total


def count_transactions(items):
    count = 0
    for item in items:
        if type(item) == list:
            count += count_transactions(item)
        else:
            count += 1
    return count


def deepest_level(items):
    deepest = 1
    for item in items:
        if type(item) == list:
            level = deepest_level(item) + 1
            if level > deepest:
                deepest = level
    return deepest


def total_spending_loop(items):
    total = 0
    stack = [items]
    while stack:
        cur = stack.pop()
        for item in cur:
            if type(item) == list:
                stack.append(item)
            else:
                total += item
    return total


if __name__ == "__main__":
    spending = [120000, [45000, 30000], 15000]
    print("Tổng chi tiêu:", total_spending(spending))
    print("Số giao dịch:", count_transactions([120000, 45000, 15000]))
    print("Số cấp sâu nhất:", deepest_level([120000, [45000, [30000]]]))
    print("Tháng chưa có giao dịch:", total_spending([]))

    print("1. Hoàn tiền:", total_spending([120000, [45000, -45000], [[250000], -50000]]))
    print("2. Đếm nhóm con:", count_transactions([120000, [45000, 30000]]))
    print("3. Đếm nhóm rỗng:", count_transactions([[]]))
    print("4. Sâu nhất ở đầu:", deepest_level([[[1]], [2], 3]))
    print("5. Nhóm rỗng depth:", deepest_level([[]]))
    sau_5000 = [1000]
    for _ in range(4999):
        sau_5000 = [sau_5000]
    print("6. Lồng 5000 cấp (loop):", total_spending_loop(sau_5000))
