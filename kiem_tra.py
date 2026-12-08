from chi_tieu_nhom import total_spending, count_transactions, deepest_level


def check_ai_total():
    if total_spending([120000, [45000, 30000], 15000]) != 210000:
        return "tổng chi tiêu sai"
    return None


def check_ai_count():
    if count_transactions([120000, 45000, 15000]) != 3:
        return "đếm giao dịch sai"
    return None


def check_ai_depth():
    if deepest_level([120000, [45000, [30000]]]) != 3:
        return "số cấp sâu nhất sai"
    return None


def check_ai_empty():
    if total_spending([]) != 0:
        return "tháng chưa có giao dịch sai"
    return None


CHECKS = [
    ("tổng chi tiêu có nhóm con", check_ai_total),
    ("đếm giao dịch", check_ai_count),
    ("số cấp sâu nhất", check_ai_depth),
    ("tháng chưa có giao dịch", check_ai_empty),
]


if __name__ == "__main__":
    passed = 0
    for name, check in CHECKS:
        try:
            err = check()
            if err is None:
                print("ĐẠT      |", name)
                passed += 1
            else:
                print("CHƯA ĐẠT |", name, "-", err)
        except Exception as error:
            print("LỖI      |", name, "-", type(error).__name__, error)
    print(f"Kết quả: {passed}/{len(CHECKS)} mục đạt")
