"""5 test mẫu cho công cụ chi tiêu.

Đây là đích để viết code theo kiểu TDD: lúc đầu cả 5 test đều đỏ,
viết xong từng hàm thì test tương ứng chuyển xanh.
Đừng sửa test cho xanh; sửa code.

Chạy: pytest            (tất cả)
      pytest -k nhom    (chỉ các test có chữ "nhom" trong tên)
      pytest -x -v      (dừng ở test đỏ đầu tiên, in chi tiết)
"""

from datetime import date

import pytest

from chi_tieu.kho import doc_csv, ghi_csv, them_khoan_chi
from chi_tieu.models import DuLieuKhongHopLe, KhoanChi
from chi_tieu.thong_ke import tong_theo_nhom,tong_theo_thang


# 1. Dataclass tự chuẩn hóa tên nhóm và từ chối số tiền không hợp lệ.
def test_khoan_chi_chuan_hoa_nhom_va_tu_choi_so_tien_sai():
    khoan = KhoanChi(date(2026, 12, 14), "  An Uong ", 35000)
    assert khoan.nhom == "an uong"

    with pytest.raises(DuLieuKhongHopLe):
        KhoanChi(date(2026, 12, 14), "an uong", -5000)
    with pytest.raises(DuLieuKhongHopLe):
        KhoanChi(date(2026, 12, 14), "an uong", 0)
    with pytest.raises(DuLieuKhongHopLe):
        KhoanChi(date(2026, 12, 14), "   ", 10000)


# 2. Ghi ra CSV rồi đọc lại phải được đúng dữ liệu cũ,
#    kể cả ghi chú có dấu tiếng Việt và có dấu phẩy.
def test_ghi_roi_doc_lai_giu_nguyen_du_lieu(tmp_path):
    duong_dan = tmp_path / "chi_tieu.csv"
    cac_khoan = [
        KhoanChi(date(2026, 12, 14), "an uong", 45000, "cơm tấm, trà đá"),
        KhoanChi(date(2026, 12, 15), "di lai", 12000),
    ]

    ghi_csv(duong_dan, cac_khoan)

    assert doc_csv(duong_dan) == cac_khoan


# 3. Dòng lỗi trong file bị bỏ qua, dòng đúng vẫn được đọc.
def test_doc_csv_bo_qua_dong_loi(tmp_path):
    duong_dan = tmp_path / "chi_tieu.csv"
    duong_dan.write_text(
        "ngay,nhom,so_tien,ghi_chu\n"
        "2026-12-14,an uong,35000,bún bò\n"
        "2026-13-01,an uong,10000,\n"   # tháng 13: ngày sai
        "2026-12-15,sach vo,abc,\n"     # số tiền không phải số
        "2026-12-16,sach vo,-100,\n",   # số tiền âm
        encoding="utf-8",
    )

    assert doc_csv(duong_dan) == [KhoanChi(date(2026, 12, 14), "an uong", 35000, "bún bò")]


# 4. File chưa có thì đọc ra rỗng; thêm khoản chi sẽ tạo file,
#    lần sau chỉ nối thêm dòng và dòng tiêu đề chỉ có một.
def test_them_khoan_chi_tao_file_moi_roi_noi_them(tmp_path):
    duong_dan = tmp_path / "chi_tieu.csv"
    assert doc_csv(duong_dan) == []

    khoan_1 = KhoanChi(date(2026, 12, 14), "an uong", 35000)
    khoan_2 = KhoanChi(date(2026, 12, 15), "giai tri", 60000, "xem phim")
    them_khoan_chi(duong_dan, khoan_1)
    them_khoan_chi(duong_dan, khoan_2)

    assert doc_csv(duong_dan) == [khoan_1, khoan_2]
    assert duong_dan.read_text(encoding="utf-8").count("ngay,nhom,so_tien") == 1


# 5. Tổng tiền theo nhóm.
def test_tong_theo_nhom():
    cac_khoan = [
        KhoanChi(date(2026, 12, 14), "an uong", 35000),
        KhoanChi(date(2026, 12, 14), "di lai", 12000),
        KhoanChi(date(2026, 12, 15), "an uong", 20000),
    ]

    assert tong_theo_nhom(cac_khoan) == {"an uong": 55000, "di lai": 12000}
    assert tong_theo_nhom([]) == {}

# 6. Tổng tiền theo tháng
def test_tong_theo_thang():
    cac_khoan = [
        KhoanChi(date(2026, 3, 14), "di lai", 12000),
        KhoanChi(date(2026, 4, 15), "an uong", 20000),
        KhoanChi(date(2026, 4, 14), "an uong", 35000),
        KhoanChi(date(2026, 12, 15), "an uong", 20000),
    ]
    
    assert tong_theo_thang(cac_khoan) == {"2026-03": 12000, "2026-04": 55000, "2026-12": 20000}