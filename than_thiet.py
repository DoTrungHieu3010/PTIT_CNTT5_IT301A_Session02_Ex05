"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Chuẩn hóa sang list mới (không sửa buyers), dùng count() nên thời gian O(n^2), bộ nhớ phụ O(n).
    cleaned = [b.strip().upper() for b in buyers]
    result = []
    for b in cleaned:
        if cleaned.count(b) >= min_orders and b not in result:
            result.append(b)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    if not buyers:
        return []
    # Chuẩn hóa và sắp xếp sang list mới: O(n log n), không sửa buyers
    cleaned = sorted(b.strip().upper() for b in buyers)
    result = []
    current = cleaned[0]
    count = 1
    # Duyệt một lần đếm từng nhóm mã giống nhau đứng cạnh nhau: O(n)
    for i in range(1, len(cleaned)):
        if cleaned[i] == current:
            count += 1
        else:
            if count >= min_orders:
                result.append(current)
            current = cleaned[i]
            count = 1
    if count >= min_orders:
        result.append(current)
    return result


if __name__ == "__main__":
    test_cases = [
        (["KH01", "KH01"], 2),
        (["kh01 ", "KH01"], 2),
        (["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        (["KH01", "KH02", "KH01", "KH03", "KH01"], 2),
        (["KH01", "KH02"], 1),
    ]
    for idx, (buyers, min_orders) in enumerate(test_cases, 1):
        r1 = loyal_customers(buyers, min_orders)
        r2 = loyal_customers_fast(buyers, min_orders)
        print(f"Bộ {idx}: hàm 1 = {r1} | hàm 2 = {r2}")
