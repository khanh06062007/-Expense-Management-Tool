"""Giao diện dòng lệnh, viết bằng argparse.

Ví dụ:
    chi-tieu them --nhom "an uong" --so-tien 35000 --ghi-chu "bún bò"
    chi-tieu xem --thang 2026-12
    chi-tieu tong --theo nhom
    chi-tieu --file du_lieu_mau.csv tong --theo thang

Phần này đã chạy được: nó chỉ gọi các hàm trong models, kho và thong_ke.
Khi các hàm đó còn TODO thì lệnh sẽ báo NotImplementedError.
"""

from __future__ import annotations

import argparse
from datetime import date

from chi_tieu.kho import doc_csv, them_khoan_chi
from chi_tieu.models import DuLieuKhongHopLe, KhoanChi
from chi_tieu.thong_ke import loc_theo_thang, tong_theo_nhom, tong_theo_thang

FILE_MAC_DINH = "chi_tieu.csv"


def tao_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="chi-tieu", description="Quản lý chi tiêu bằng file CSV.")
    parser.add_argument("--file", default=FILE_MAC_DINH, help=f"file CSV dữ liệu (mặc định {FILE_MAC_DINH})")
    lenh = parser.add_subparsers(dest="lenh", required=True)

    p_them = lenh.add_parser("them", help="thêm một khoản chi")
    p_them.add_argument("--ngay", type=date.fromisoformat, default=date.today(), help="YYYY-MM-DD, mặc định hôm nay")
    p_them.add_argument("--nhom", required=True)
    p_them.add_argument("--so-tien", type=int, required=True)
    p_them.add_argument("--ghi-chu", default="")

    p_xem = lenh.add_parser("xem", help="liệt kê các khoản chi")
    p_xem.add_argument("--thang", help="chỉ xem tháng này, dạng YYYY-MM")

    p_tong = lenh.add_parser("tong", help="tính tổng")
    p_tong.add_argument("--theo", choices=["nhom", "thang"], default="nhom")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = tao_parser().parse_args(argv)

    if args.lenh == "them":
        try:
            khoan = KhoanChi(args.ngay, args.nhom, args.so_tien, args.ghi_chu)
        except DuLieuKhongHopLe as loi:
            print(f"Lỗi: {loi}")
            return 1
        them_khoan_chi(args.file, khoan)
        print(f"Đã thêm: {khoan.ngay} | {khoan.nhom} | {khoan.so_tien:,}đ")
        return 0

    cac_khoan = doc_csv(args.file)

    if args.lenh == "xem":
        if args.thang:
            cac_khoan = loc_theo_thang(cac_khoan, args.thang)
        for k in cac_khoan:
            print(f"{k.ngay} | {k.nhom:<12} | {k.so_tien:>10,}đ | {k.ghi_chu}")
        print(f"Tổng cộng: {sum(k.so_tien for k in cac_khoan):,}đ ({len(cac_khoan)} khoản)")
        return 0

    # args.lenh == "tong"
    tong = tong_theo_nhom(cac_khoan) if args.theo == "nhom" else tong_theo_thang(cac_khoan)
    for ten, so_tien in sorted(tong.items()):
        print(f"{ten:<12} {so_tien:>10,}đ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
