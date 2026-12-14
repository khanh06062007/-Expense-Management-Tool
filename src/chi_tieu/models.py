"""Mô hình dữ liệu: một khoản chi.

Kiến thức tuần 2 dùng ở đây: dataclass, type hint, exception tự định nghĩa.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date


class DuLieuKhongHopLe(ValueError):
    """Lỗi khi một khoản chi có dữ liệu sai: số tiền không dương, nhóm rỗng, ngày sai...

    Kế thừa ValueError để chỗ nào bắt ValueError cũng bắt được lỗi này.
    """


@dataclass
class KhoanChi:
    """Một khoản chi.

    Thuộc tính:
        ngay: ngày chi.
        nhom: tên nhóm, ví dụ "an uong", "di lai". Luôn được lưu ở dạng
            đã bỏ khoảng trắng hai đầu và viết thường.
        so_tien: số tiền (đồng), số nguyên dương.
        ghi_chu: ghi chú tùy ý, có thể rỗng.
    """

    ngay: date
    nhom: str
    so_tien: int
    ghi_chu: str = ""

    def __post_init__(self) -> None:
        """Chuẩn hóa và kiểm tra dữ liệu ngay sau khi dataclass tạo xong đối tượng.

        Cần làm:
        - nhom: bỏ khoảng trắng hai đầu và viết thường (gán lại vào self.nhom).
          Nếu sau đó nhom rỗng thì raise DuLieuKhongHopLe.
        - so_tien: phải là int và lớn hơn 0, nếu không thì raise DuLieuKhongHopLe.

        Gợi ý: str.strip(), str.lower(), isinstance(...).
        """
        # TODO(Khanh): viết phần chuẩn hóa và kiểm tra ở đây.
        self.nhom = self.nhom.strip().lower()
        if(self.nhom == ""):
            raise DuLieuKhongHopLe("Tên nhóm không hợp lệ")
        if((not isinstance(self.so_tien,int)) or (self.so_tien <= 0)):
            raise DuLieuKhongHopLe("Số tiền không hợp lệ")
        
    @classmethod
    def tu_dong(cls, dong: dict[str, str]) -> KhoanChi:
        """Tạo KhoanChi từ một dòng CSV (dict do csv.DictReader trả về).

        Ví dụ dòng: {"ngay": "2026-12-14", "nhom": "an uong",
                     "so_tien": "35000", "ghi_chu": "bún bò"}

        Cần làm:
        - Đổi "ngay" sang date (date.fromisoformat), "so_tien" sang int.
        - "ghi_chu" có thể thiếu hoặc là None, khi đó dùng "".
        - Nếu ngày hoặc số tiền không đổi được (ValueError, KeyError, TypeError)
          thì raise DuLieuKhongHopLe (dùng `raise ... from err` để giữ lỗi gốc).
        """
        # TODO(Khanh) 
        try:
            ngay = date.fromisoformat(dong["ngay"])
            so_tien = int(dong["so_tien"])
            nhom = dong["nhom"]
            ghi_chu = ("" if dong["ghi_chu"] == None else dong["ghi_chu"])
            return KhoanChi(ngay,nhom,so_tien,ghi_chu)
        except (ValueError,KeyError,TypeError) as err:
            raise DuLieuKhongHopLe("Dữ liệu không hợp lệ") from err

    def thanh_dong(self) -> dict[str, str]:
        """Đổi KhoanChi thành dict để csv.DictWriter ghi ra.

        Ngày ghi theo dạng ISO "YYYY-MM-DD" (date.isoformat()), số tiền ghi
        thành chuỗi. Khóa của dict phải đúng với COT trong kho.py.
        """
        # TODO(Khanh)
        dong = dict()
        dong["ngay"] = self.ngay.strftime("%Y-%m-%d")
        dong["nhom"] = self.nhom
        dong["so_tien"] = str(self.so_tien)
        dong["ghi_chu"] = self.ghi_chu
        return dong
