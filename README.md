# Hệ Thống Mô Phỏng AFC (IPAPSA)

Hệ thống mô phỏng AFC (Acoustic Feedback Cancellation) so sánh 4 thuật toán lọc thích nghi: **APA**, **NLMS**, **IPNLMS**, và **IPAPA**.

---

## Mục Lục

1. [Giới thiệu](#1-giới-thiệu)
2. [Cấu trúc thư mục](#2-cấu-trúc-thư-mục)
3. [Yêu cầu hệ thống](#3-yêu-cầu-hệ-thống)
4. [Khởi động](#4-khởi-động)
5. [Hướng dẫn sử dụng trên CMD](#5-hướng-dẫn-sử-dụng-trên-cmd)
6. [Các thuật toán](#6-các-thuật-toán)
7. [Đầu ra](#7-đầu-ra)
8. [Kết quả mẫu](#8-kết-quả-mẫu)

---

## 1. Giới thiệu

Hệ thống mô phỏng AFC thực hiện việc hủy bỏ tác động phản hồi âm (acoustic feedback) bằng các thuật toán lọc thích nghi. Mục tiêu là đánh giá độ sai lệch (misalignment) giữa hệ số lọc được học và đường dẫn thật (echo path).

| Thuật toán | Mô tả |
|------------|-------|
| **APA**    | Affine Projection Algorithm - thuật toán chiếu affin |
| **NLMS**   | Normalized Least Mean Square - BTD bình phương trung bình chuẩn hóa |
| **IPNLMS** | Improved Proportionate NLMS - NLMS phân bổ tỷ lệ cường độ |
| **IPAPA**  | Improved Proportionate APA - APA phân bổ tỷ lệ cường độ |

---

## 2. Cấu trúc thư mục

```
AFC_Python/
|-- code/
|   |-- main.py           # Điểm đầu vào - chạy file này để khởi động hệ thống
|   |-- system_run.py     # Menu tương tác và logic vẽ hình
|   |-- init.py           # Khởi tạo tham số
|   |-- loader.py         # Đọc dữ liệu .mat
|   |-- modify.py         # Cấu hình 4 thuật toán
|   |-- clean.py          # Xóa nội dung thư mục đầu ra
|   |-- csv_.py           # Tiện ích CSV
|   |-- plot.py           # Tiện ích vẽ hình
|-- sound/
|   |-- ex_eusipco_2010.mat   # File dữ liệu âm thanh đầu vào
|-- figure/               # Thư mục lưu ảnh kết quả (.png)
|-- csv/                  # Thư mục lưu dữ liệu misalignment (.csv)
|-- requirements.txt     # Danh sách thư viện cần cài (dùng `pip install -r`)
```

---

## 3. Yêu cầu hệ thống

- **Python**: 3.10 trở lên
- **NumPy**, **SciPy**, **Matplotlib**: đã liệt kê trong file `requirements.txt`

### Cài tất cả thư viện bằng một lệnh duy nhất

```cmd
pip install -r requirements.txt
```

File `requirements.txt` chứa danh sách đầy đủ thư viện cần thiết. Chỉ cần chạy lệnh trên, tất cả thư viện sẽ được cài đặt tự động trong một lần.


## 4. Khởi động

### Bước 1: Mở CMD

### Bước 2: Di chuyển đến thư mục code

```cmd
cd /d "C:\Documents\NCKH\IPAPSA for AFC using prefilter in HAs\AFC_Python\code"
```

### Bước 3: Chạy chương trình

```cmd
python main.py
```

---

## 5. Hướng dẫn sử dụng trên CMD

Sau khi khởi động, bạn sẽ thấy menu chính:

```
=================================================================
            AFC Simulation System  (IPAPSA)
=================================================================
  This system compares 4 adaptive filtering algorithms:
    APA    - Affine Projection Algorithm
    NLMS   - Normalized LMS
    IPNLMS - Improved Proportionate NLMS
    IPAPA  - Improved Proportionate APA

  Each run clears previous results.
=================================================================

Main Menu:
  1. APA     - Run Affine Projection Algorithm
  2. NLMS    - Run Normalized LMS
  3. IPNLMS  - Run Improved Proportionate NLMS
  4. IPAPA   - Run Improved Proportionate APA
  5. ALL     - Run all 4 algorithms and compare

  s. Show    - View saved figures
  c. Clear   - Clear all saved figures and data
  q. Quit
```

### Chạy một thuật toán

Gõ số tương ứng và nhấn Enter:

```
Your choice: 1    <- chạy APA
Your choice: 2    <- chạy NLMS
Your choice: 3    <- chạy IPNLMS
Your choice: 4    <- chạy IPAPA
```

### Chạy tất cả thuật toán cùng lúc

```
Your choice: 5
```

Hệ thống sẽ chạy lần lượt 4 thuật toán, vẽ đồ thị so sánh, và hiển thị kết quả trung bình misalignment.

### Xem ảnh đã lưu

```
Your choice: s
```

Menu phụ hiện ra cho phép chọn từng ảnh để xem.

### Xóa dữ liệu đầu ra

```
Your choice: c
```

Lệnh này xóa toàn bộ file trong thư mục `figure/` và `csv/`.

### Thoát

```
Your choice: q
```

---

## 6. Các thuật toán

### 6.1. APA (Affine Projection Algorithm)

Thuật toán chiếu affin sử dụng ma trận đầu vào đa chiều để cập nhật hệ số lọc.

- **Tham số chính**: `miu` (kích thước bước), `ord` (chiều dài filter), `p` (bậc chiếu), `dlt` (hệ số chính quy hóa)

### 6.2. NLMS (Normalized LMS)

Dạng chuẩn hóa của thuật toán LMS, giảm tốc độ hội tụ khi tín hiệu đầu vào lớn.

- **Tham số chính**: `miu`, `ord`

### 6.3. IPNLMS (Improved Proportionate NLMS)

Phiên bản cải tiến của NLMS, phân bổ tốc độ học nhanh hơn cho các hệ số lọc có trị tuyệt đối lớn hơn.

- **Tham số chính**: `miu`, `ord`, `a` (hệ số điều chỉnh tỷ lệ)

### 6.4. IPAPA (Improved Proportionate APA)

Kết hợp ưu điểm của APA và kỹ thuật phân bổ tỷ lệ cường độ.

- **Tham số chính**: `miu`, `ord`, `p`, `dlt`, `a`

---

## 7. Đầu ra

### 7.1. Đồ thị (PNG)

Sau khi chạy, các ảnh được lưu tại:

```
AFC_Python\figure\
|-- APA.png      # Đồ thị misalignment APA
|-- NLMS.png     # Đồ thị misalignment NLMS
|-- IPNLMS.png   # Đồ thị misalignment IPNLMS
|-- IPAPA.png    # Đồ thị misalignment IPAPA
|-- combined.png # Đồ thị so sánh tất cả 4 thuật toán
```

### 7.2. Dữ liệu CSV

```
AFC_Python\csv\
|-- misalignment_APA.csv
|-- misalignment_NLMS.csv
|-- misalignment_IPNLMS.csv
|-- misalignment_IPAPA.csv
```

Mỗi file CSV có 2 cột: `Time` (giây) và `Misalignment` (dB).

---

## 8. Kết quả mẫu

Khi chạy tùy chọn **5 (ALL)**, kết quả trung bình misalignment trong khoảng 0.2s - 1.0s:

| Thuật toán  | Misalignment trung bình |
|-------------|--------------------------|
| APA         | ~-13.6 dB                |
| NLMS        | ~-5.8 dB                 |
| IPNLMS      | ~-15.8 dB                |
| **IPAPA**   | **~-17.5 dB** (tốt nhất) |

> Giá trị **càng âm, càng tốt** (misalignment càng thấp thì hệ số lọc càng gần đường dẫn thật).

---

## Lỗi thường gặp

| Lỗi                                                  | Nguyên nhân                          | Khắc phục                                      |
|------------------------------------------------------|--------------------------------------|------------------------------------------------|
| `ModuleNotFoundError: No module 'numpy'`               | Chưa cài thư viện                    | `pip install -r requirements.txt`              |
| `FileNotFoundError: ex_eusipco_2010.mat`             | File .mat không tồn tại              | Kiểm tra thư mục `sound/`                      |
| Cửa sổ đóng tự động khi chạy trên CMD             | Do matplotlib backend                | Đóng cửa sổ thủ công hoặc dùng tùy chọn `s` để xem |

---

## Chỉnh sửa

Nếu cần chỉnh sửa tham số học, tham khảo file `init.py` và `modify.py` trong thư mục `code/`.
