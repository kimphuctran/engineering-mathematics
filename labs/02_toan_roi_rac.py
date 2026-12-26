"""Thực hành Bài 6–10. Chạy bằng Python 3.9+ từ thư mục gốc của học phần."""

from collections import Counter
from heapq import heappop, heappush
from itertools import product
from math import inf


def chap_nhan(yeu_cau, ma_hop_le, truc_tuyen, co_ban_luu):
    """Quyết định ghi nhận một phiếu kiểm tra."""
    return yeu_cau and ma_hop_le and (truc_tuyen or co_ban_luu)


def lich_som(thoi_luong, tien_nhiem):
    """Trả về {việc: (bắt đầu, kết thúc)} khi luôn có đủ nguồn lực."""
    if set(thoi_luong) != set(tien_nhiem):
        raise ValueError("Mỗi công việc cần có một danh sách tiền nhiệm.")
    if any(t < 0 for t in thoi_luong.values()):
        raise ValueError("Thời lượng phải không âm.")
    ke_tiep = {viec: [] for viec in thoi_luong}
    bac_vao = {}
    for viec, danh_sach in tien_nhiem.items():
        truoc = set(danh_sach)
        if not truoc <= thoi_luong.keys():
            raise ValueError("Tiền nhiệm chưa được khai báo.")
        bac_vao[viec] = len(truoc)
        for t in truoc:
            ke_tiep[t].append(viec)

    san_sang = [v for v in thoi_luong if bac_vao[v] == 0]
    bat_dau = dict.fromkeys(thoi_luong, 0)
    lich = {}
    while san_sang:
        v = san_sang.pop()
        ket_thuc = bat_dau[v] + thoi_luong[v]
        lich[v] = bat_dau[v], ket_thuc
        for w in ke_tiep[v]:
            bat_dau[w] = max(bat_dau[w], ket_thuc)
            bac_vao[w] -= 1
            if bac_vao[w] == 0:
                san_sang.append(w)
    if len(lich) != len(thoi_luong):
        raise ValueError("Quan hệ công việc có chu trình.")
    return lich


def thong_ke_co(tap_a, tap_b, tap_c):
    """Đếm phiếu có cờ bằng hai cách độc lập trên cùng các mã phiếu."""
    tong_don = len(tap_a) + len(tap_b) + len(tap_c)
    tong_doi = len(tap_a & tap_b) + len(tap_a & tap_c) + len(tap_b & tap_c)
    giao_ba = len(tap_a & tap_b & tap_c)
    so_hop = tong_don - tong_doi + giao_ba
    dem = Counter()
    for ma in tap_a | tap_b | tap_c:
        so_co = (ma in tap_a) + (ma in tap_b) + (ma in tap_c)
        dem[so_co] += 1
    assert so_hop == sum(dem.values())
    return so_hop, dict(sorted(dem.items()))


def dem_lich(n):
    """Số chuỗi n bit trong đó hai bit 1 không bao giờ kề nhau."""
    if n < 0:
        raise ValueError("Độ dài phải không âm.")
    hien_tai, tiep = 1, 2
    for _ in range(n):
        hien_tai, tiep = tiep, hien_tai + tiep
    return hien_tai


def duong_ngan_nhat(cung, nguon, dich):
    """Tìm một đường ngắn nhất. Đỉnh là chuỗi tên, trọng số là số nguyên >= 0."""
    if nguon not in cung or dich not in cung:
        raise ValueError("Thiếu đỉnh nguồn hoặc đích.")
    for danh_sach in cung.values():
        for v, trong_so in danh_sach:
            if v not in cung or not isinstance(trong_so, int) or trong_so < 0:
                raise ValueError("Cung cần đỉnh đã khai báo và trọng số nguyên không âm.")

    khoang_cach = {nguon: 0}
    truoc = {}
    hang_doi = [(0, nguon)]
    while hang_doi:
        d, u = heappop(hang_doi)
        if d != khoang_cach[u]:
            continue
        if u == dich:
            duong = [dich]
            while duong[-1] != nguon:
                duong.append(truoc[duong[-1]])
            return d, list(reversed(duong))
        for v, trong_so in cung[u]:
            moi = d + trong_so
            if moi < khoang_cach.get(v, inf):
                khoang_cach[v] = moi
                truoc[v] = u
                heappush(hang_doi, (moi, v))
    return inf, []


def main():
    trang_thai = list(product((False, True), repeat=4))
    dung = sum(chap_nhan(*bo) for bo in trang_thai)
    duyet_nham = sum(
        ((r and i and d) or v) and not chap_nhan(r, i, d, v)
        for r, i, d, v in trang_thai
    )
    assert (dung, duyet_nham) == (3, 6)
    print(f"Bài 6 — {dung}/16 trạng thái được nhận. Biểu thức sai nhận thừa {duyet_nham}.")

    thoi_luong = {"A": 2, "B": 5, "C": 3, "D": 4, "E": 2, "F": 1}
    tien_nhiem = {"A": [], "B": ["A"], "C": ["A"], "D": ["B", "C"],
                  "E": ["C"], "F": ["D", "E"]}
    lich = lich_som(thoi_luong, tien_nhiem)
    assert lich == {"A": (0, 2), "B": (2, 7), "C": (2, 5), "D": (7, 11),
                    "E": (5, 7), "F": (11, 12)}
    print("Bài 7 —", ", ".join(f"{v}: {lich[v][0]}–{lich[v][1]}" for v in sorted(lich)))

    # Dựng 120 mã phiếu giả lập từ số phiếu nằm trong từng miền rời nhau.
    a = set(range(1, 16)) | set(range(31, 40)) | {42, 43}
    b = set(range(16, 24)) | set(range(31, 37)) | set(range(40, 44))
    c = set(range(24, 31)) | set(range(37, 44))
    so_hop, theo_so_co = thong_ke_co(a, b, c)
    assert (len(a), len(b), len(c)) == (26, 18, 14)
    assert (len(a & b), len(a & c), len(b & c), len(a & b & c)) == (8, 5, 4, 2)
    assert (so_hop, theo_so_co) == (43, {1: 30, 2: 11, 3: 2})
    print(f"Bài 8 — {so_hop}/120 phiếu có cờ. Số phiếu theo số cờ: {theo_so_co}.")

    for n in range(9):
        liet_ke = sum("11" not in "".join(x) for x in product("01", repeat=n))
        assert liet_ke == dem_lich(n)
    print("Bài 9 — Số lịch theo độ dài 0–6:", [dem_lich(n) for n in range(7)])

    cung = {"S": [("A", 4), ("B", 2)], "B": [("A", 1), ("C", 5), ("D", 8)],
            "A": [("C", 2), ("D", 7)], "C": [("D", 1), ("T", 6)],
            "D": [("T", 3)], "T": []}
    d, duong = duong_ngan_nhat(cung, "S", "T")
    assert (d, duong) == (9, ["S", "B", "A", "C", "D", "T"])
    print("Bài 10 —", " → ".join(duong), f"({d} phút)")


if __name__ == "__main__":
    main()
