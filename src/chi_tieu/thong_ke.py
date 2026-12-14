"""Các phép tính trên danh sách khoản chi. Không đụng tới file.

Kiến thức tuần 2 dùng ở đây: comprehension, dict, type hint.
"""

from __future__ import annotations

from collections.abc import Iterable

from chi_tieu.models import KhoanChi


def tong_theo_nhom(cac_khoan: Iterable[KhoanChi]) -> dict[str, int]:
    """Trả về tổng tiền theo nhóm, ví dụ {"an uong": 55000, "di lai": 12000}.

    Danh sách rỗng thì trả về {}.
    Gợi ý: tong[nhom] = tong.get(nhom, 0) + so_tien.
    """
    # TODO(Khanh)
    tong = dict()
    for khoan in cac_khoan:
        nhom = khoan.nhom
        tong[nhom] = tong.get(nhom, 0) +  khoan.so_tien
    return tong

def tong_theo_thang(cac_khoan: Iterable[KhoanChi]) -> dict[str, int]:
    """Trả về tổng tiền theo tháng, khóa dạng "YYYY-MM", ví dụ {"2026-12": 271000}.

    Gợi ý: f"{k.ngay.year}-{k.ngay.month:02d}" hoặc k.ngay.strftime("%Y-%m").
    Hàm này không có trong 5 test mẫu: tự viết thêm test thứ 6 cho nó.
    """
    # TODO(Khanh)
    tong: dict[str,int] = []
    for khoan in cac_khoan:
        ngay = khoan.ngay.strftime("%Y-%m")
        tong[ngay] = tong.get(ngay, 0) +  khoan.so_tien
    return tong

def loc_theo_thang(cac_khoan: Iterable[KhoanChi], thang: str) -> list[KhoanChi]:
    """Trả về các khoản chi thuộc tháng `thang` (dạng "YYYY-MM"), giữ nguyên thứ tự.

    Gợi ý: viết bằng một list comprehension.
    """
    # TODO(Khanh)
    return (list(khoan) for khoan in cac_khoan if khoan.ngay.strftime("%Y-%m") == thang)