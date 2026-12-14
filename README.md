# Công cụ quản lý chi tiêu (tuần 2)

Công cụ dòng lệnh ghi lại các khoản chi, lưu bằng file CSV, có 5 test pytest.
Sản phẩm tuần 2 (14–20/12/2026) trong lộ trình xin thực tập AI.

**Học được gì:** venv và pip, dataclass, type hint, exception tự định nghĩa,
module và package, comprehension, đọc/ghi file CSV, pytest.

## Cấu trúc

```
chi-tieu-tuan-2/
├── pyproject.toml          # thông tin gói, lệnh chi-tieu, cấu hình pytest
├── .gitignore
├── du_lieu_mau.csv         # dữ liệu mẫu để thử lệnh
├── src/chi_tieu/
│   ├── models.py           # dataclass KhoanChi + lỗi DuLieuKhongHopLe   (TODO)
│   ├── kho.py              # đọc/ghi CSV                                 (TODO)
│   ├── thong_ke.py         # tổng theo nhóm, theo tháng, lọc tháng       (TODO)
│   ├── cli.py              # giao diện dòng lệnh argparse                (đã xong)
│   └── __main__.py         # cho phép chạy python -m chi_tieu
└── tests/test_chi_tieu.py  # 5 test mẫu (đã xong, lúc đầu đỏ hết)
```

Phần có chữ `TODO(Khanh)` là phần tự viết. `cli.py` và test đã viết sẵn:
code đúng thì CLI chạy được và test xanh.

## 1. Tạo venv và cài đặt

Cần Python 3.12 trở lên (`python3 --version`).

Linux, macOS, WSL:

```bash
cd chi-tieu-tuan-2
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Windows PowerShell:

```powershell
cd chi-tieu-tuan-2
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

`-e` là cài kiểu "editable": sửa code trong `src/` thì không cần cài lại.
`[dev]` cài thêm pytest (khai báo trong `pyproject.toml`).
Thoát venv: `deactivate`. Kiểm tra đang ở trong venv: `which python` (hoặc `where python`).

## 2. Chạy test

```bash
pytest            # chạy cả 5 test
pytest -x -v      # dừng ở test đỏ đầu tiên, in chi tiết
pytest -k nhom    # chỉ chạy test có chữ "nhom" trong tên
```

Lúc mới tải về, kết quả đúng là `5 failed`. Việc của tuần là làm cho thành `5 passed`
mà không sửa file test.

## 3. Chạy công cụ

```bash
chi-tieu --file du_lieu_mau.csv xem
chi-tieu --file du_lieu_mau.csv xem --thang 2026-12
chi-tieu --file du_lieu_mau.csv tong --theo nhom
chi-tieu --file du_lieu_mau.csv tong --theo thang
chi-tieu them --nhom "an uong" --so-tien 35000 --ghi-chu "bún bò"
chi-tieu --help
```

Không có `--file` thì dữ liệu ghi vào `chi_tieu.csv` ở thư mục hiện tại
(file này nằm trong `.gitignore` để chi tiêu thật không lên GitHub).
Lệnh `chi-tieu` có sau khi `pip install -e .`; cách khác: `python -m chi_tieu ...`.

## 4. Thứ tự làm gợi ý trong tuần

| Ngày | Việc | Test chuyển xanh |
| --- | --- | --- |
| T2 14/12 | Đọc Python Tutorial phần 9.7 (dataclass), 8 (lỗi). Tạo venv, cài, chạy `pytest` thấy 5 đỏ. `git init`, commit khung. | – |
| T3 15/12 | `KhoanChi.__post_init__` | test 1 |
| T4 16/12 | `thanh_dong`, `tu_dong`, `ghi_csv`, `doc_csv` | test 2, 3 |
| T5 17/12 | `them_khoan_chi` | test 4 |
| T6 18/12 | `tong_theo_nhom`, rồi `tong_theo_thang`, `loc_theo_thang` | test 5 |
| T7 19/12 | Tự viết test thứ 6 cho `tong_theo_thang`; thử các lệnh CLI với `du_lieu_mau.csv` | test 6 của mình |
| CN 20/12 | Viết lại README theo lời mình, đẩy repo lên GitHub, ghi nhật ký tuần 2 vào learning-log | – |

Mỗi khi một test xanh thì commit một lần, ví dụ `git commit -m "Đọc và ghi CSV"`.

## 5. Việc tự làm thêm (không bắt buộc)

- Test 6: `tong_theo_thang` với khoản chi ở hai tháng khác nhau.
- Lệnh `xoa` hoặc `sua` một khoản chi theo số thứ tự.
- Lệnh `tong` in thêm phần trăm mỗi nhóm.
- Tuần 4 lộ trình sẽ đổi chỗ lưu sang SQLite: chỉ cần viết lại `kho.py`,
  nên giữ mọi thao tác file ở đúng module đó.

## Tự kiểm tra trước khi xong tuần

- [ ] `pytest` báo `5 passed` (hoặc 6 nếu có test riêng)
- [ ] Cả bốn lệnh `them`, `xem`, `tong --theo nhom`, `tong --theo thang` chạy được
- [ ] Không còn `TODO(Khanh)` và `NotImplementedError` trong `src/`
- [ ] Repo trên GitHub có README này (viết lại theo ý mình) và không có `.venv/`, `chi_tieu.csv`
