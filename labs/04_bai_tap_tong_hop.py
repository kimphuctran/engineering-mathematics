"""Chọn lô kiểm tra theo tổn thất kỳ vọng. Toàn bộ dữ liệu là giả định."""

from fractions import Fraction as F
from itertools import combinations


# Tên, xác suất lỗi ban đầu, độ nhạy, độ đặc hiệu, tín hiệu dương?,
# tổn thất nếu bỏ lọt, số phút, số ống thuốc thử.
LO = [
    ("A", F(1, 10), F(9, 10), F(9, 10), True, 22, 4, 0),
    ("B", F(1, 5), F(4, 5), F(4, 5), True, 18, 3, 1),
    ("C", F(1, 10), F(4, 5), F(4, 5), True, 26, 3, 0),
    ("D", F(2, 5), F(3, 4), F(3, 4), False, 22, 2, 1),
]


def hau_nghiem(p, do_nhay, do_dac_hieu, duong):
    """Xác suất lỗi sau khi quan sát tín hiệu."""
    neu_loi = do_nhay if duong else 1 - do_nhay
    neu_tot = 1 - do_dac_hieu if duong else do_dac_hieu
    xac_suat_tin_hieu = p * neu_loi + (1 - p) * neu_tot
    if not xac_suat_tin_hieu:
        raise ValueError("Tín hiệu có xác suất bằng 0 trong mô hình.")
    return p * neu_loi / xac_suat_tin_hieu


def phuong_an_lap(prior_c):
    """Tạo danh sách (tên, số phút, số ống, giá trị kỳ vọng) cho bộ giả định."""
    du_lieu = []
    for ten, p, se, sp, duong, ton_that, phut, ong in LO:
        q = hau_nghiem(prior_c if ten == "C" else p, se, sp, duong)
        du_lieu.append((ten, phut, ong, q * ton_that))
    return du_lieu


def liet_ke(cong_viec, ngan_sach, so_ong):
    """Tính giá trị từng tập khả thi, kể cả tập rỗng."""
    ket_qua = {}
    for k in range(len(cong_viec) + 1):
        for tap in combinations(cong_viec, k):
            if sum(v[1] for v in tap) <= ngan_sach and sum(v[2] for v in tap) <= so_ong:
                ket_qua[tuple(v[0] for v in tap)] = sum((v[3] for v in tap), F(0))
    return ket_qua


def gia_tri_quy_hoach_dong(cong_viec, ngan_sach, so_ong):
    """Giá trị tối ưu trên hai trục tài nguyên bằng quy hoạch động 0–1."""
    bang = [[F(0)] * (so_ong + 1) for _ in range(ngan_sach + 1)]
    for _, phut, ong, gia_tri in cong_viec:
        for t in range(ngan_sach, phut - 1, -1):
            for r in range(so_ong, ong - 1, -1):
                bang[t][r] = max(bang[t][r], gia_tri + bang[t - phut][r - ong])
    return bang[ngan_sach][so_ong]


def main():
    for prior_c in (F(1, 10), F(3, 43), F(1, 20)):
        du_lieu = phuong_an_lap(prior_c)
        for t in range(13):
            for r in range(3):
                assert max(liet_ke(du_lieu, t, r).values()) == gia_tri_quy_hoach_dong(du_lieu, t, r)
        tap = liet_ke(du_lieu, 6, 1)
        tot_nhat = max(tap.values())
        chon = ["+".join(k) for k, v in tap.items() if v == tot_nhat]
        if prior_c == F(1, 10):
            assert len(tap) == 8
            assert [v[3] for v in du_lieu] == [11, 9, 8, 4]
            assert tot_nhat == 17 and chon == ["B+C"]
            for cap, gia_tri in tap.items():
                print(f"{'+'.join(cap) or '∅'}: {gia_tri}")
        elif prior_c == F(3, 43):
            assert set(chon) == {"A+D", "B+C"}
        else:
            assert chon == ["A+D"]
        print(f"p_C = {prior_c}: {', '.join(chon)}, lợi ích = {tot_nhat}")


if __name__ == "__main__":
    main()
