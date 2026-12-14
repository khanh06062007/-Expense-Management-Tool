"""Đọc và ghi danh sách khoản chi vào file CSV.

Mọi thao tác với file nằm ở module này. Tuần 4 lộ trình sẽ đổi sang lưu bằng
SQLite: khi đó chỉ cần viết lại module này, phần còn lại giữ nguyên.

Kiến thức tuần 2 dùng ở đây: đọc/ghi file, module csv, pathlib, exception.
"""

from __future__ import annotations

import csv
from collections.abc import Iterable
from pathlib import Path

from chi_tieu.models import DuLieuKhongHopLe, KhoanChi

# Thứ tự cột trong file CSV (dòng tiêu đề).
COT = ["ngay", "nhom", "so_tien", "ghi_chu"]


def doc_csv(duong_dan: str | Path) -> list[KhoanChi]:
    """Đọc file CSV và trả về danh sách KhoanChi theo đúng thứ tự trong file.

    - File chưa tồn tại: trả về danh sách rỗng (chưa có khoản chi nào).
    - Dòng nào lỗi (ngày sai, số tiền không phải số, số tiền âm...): bỏ qua
      dòng đó, đọc tiếp các dòng còn lại.

    Gợi ý: Path(duong_dan).exists(), open(..., encoding="utf-8", newline=""),
    csv.DictReader, KhoanChi.tu_dong, try/except DuLieuKhongHopLe.
    """
    # TODO(Khanh)
    raise NotImplementedError("TODO: viết doc_csv")


def ghi_csv(duong_dan: str | Path, cac_khoan: Iterable[KhoanChi]) -> None:
    """Ghi đè toàn bộ file: một dòng tiêu đề (COT) rồi mỗi khoản chi một dòng.

    Gợi ý: open(..., "w", encoding="utf-8", newline=""), csv.DictWriter
    với fieldnames=COT, writeheader(), writerow(khoan.thanh_dong()).
    Nhớ newline="": thiếu nó thì trên Windows sẽ có dòng trống xen giữa.
    """
    # TODO(Khanh)
    raise NotImplementedError("TODO: viết ghi_csv")


def them_khoan_chi(duong_dan: str | Path, khoan: KhoanChi) -> None:
    """Thêm một khoản chi vào cuối file, không viết lại các dòng cũ.

    - File chưa có: tạo file mới, ghi dòng tiêu đề rồi ghi khoản chi.
    - File đã có: chỉ nối thêm một dòng (mở với chế độ "a").
    Dòng tiêu đề chỉ được xuất hiện một lần.
    """
    # TODO(Khanh)
    raise NotImplementedError("TODO: viết them_khoan_chi")
