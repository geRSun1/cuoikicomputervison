# Khôi phục ảnh văn bản mất nét bằng U-Net và đánh giá OCR

[![Chạy thử trên Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/geRSun1/cuoikicomputervison/blob/main/Demo.ipynb)
[Notebook thực nghiệm trên Colab](https://colab.research.google.com/github/geRSun1/cuoikicomputervison/blob/main/CuoiKi_CV.ipynb) · [Bảng kết quả](HDC2021/training_results/evaluation_epoch9/ocr_25pct_otsu/tong_hop.csv) · [Trọng số epoch 9](HDC2021/unet_12steps_epoch9.pt)

Ảnh gần với bản rõ hơn có giúp máy đọc chữ chính xác hơn không? Trên 480 cặp xác thực của HDC2021, U-Net giảm 15,66% sai số mức xám ở vùng giữa ảnh. Khi Tesseract đọc cả trang, tỷ lệ lỗi ký tự lại tăng 4,27 điểm phần trăm.

![Đối chiếu ảnh đầu vào, hai bộ lọc, U-Net và ảnh tham chiếu tại mức mờ 3](HDC2021/training_results/evaluation_epoch9/ocr_25pct_otsu/mau_3.png)

## Thử với một ảnh riêng

1. Mở [bản chạy thử trên Colab](https://colab.research.google.com/github/geRSun1/cuoikicomputervison/blob/main/Demo.ipynb). Có thể dùng CPU, không cần gắn Google Drive hay tải bộ ảnh HDC2021.
2. Chạy lần lượt ba ô mã. Hai ô đầu cài Tesseract và nạp U-Net từ checkpoint epoch 9 của kho này.
3. Ở ô cuối, chọn ngôn ngữ và tải một ảnh văn bản lên phiên Colab. Tệp ZIP trả về gồm ảnh gốc ở dạng xám, ảnh khôi phục và hai bản văn bản OCR. Nên đối chiếu cả hai trước khi sử dụng.

## Dữ liệu và kết quả

| Đường dẫn | Nội dung |
| --- | --- |
| [CuoiKi_CV.ipynb](CuoiKi_CV.ipynb) | Các bước ghép cặp, huấn luyện, nạp lại checkpoint và đánh giá trong Colab |
| [HDC2021/csv](HDC2021/csv) | 12 bảng ghép cặp theo mức mờ, gồm 1.920 cặp huấn luyện và 480 cặp xác thực |
| [HDC2021](HDC2021) | Trọng số từ epoch 1 đến 10. Epoch 1 chỉ lưu trọng số, từ epoch 2 lưu cả trạng thái Adam và sai số |
| [Lịch sử huấn luyện](HDC2021/training_results/training_history.csv) | Sai số ghi trong checkpoint từ epoch 2 đến 10 |
| [So sánh theo epoch](HDC2021/training_results/comparison_3_steps) | Ảnh và số đo tại Step 3, 7, 13 |
| [Kết quả đầy đủ](HDC2021/training_results/evaluation_epoch9/ocr_25pct_otsu) | Kết quả 480 trang, chỉ số theo từng ảnh và từng mức mờ |

### Tải ảnh gốc

12 tệp ZIP có tổng dung lượng **29,93 GB**. Kho này lưu [danh mục tải từ Zenodo](HDC2021/archives.json) thay cho ZIP. Kích thước và MD5 của từng tệp khớp với bộ ảnh dùng trong dự án. Công cụ tải dùng thư viện chuẩn Python 3.9 trở lên.

```bash
git clone https://github.com/geRSun1/cuoikicomputervison.git
cd cuoikicomputervison
python download_hdc.py --list
```

Tải riêng ba mức mờ để xem các ảnh so sánh, hoặc bỏ `--steps` để tải cả 12 mức. Các tệp đã có được kiểm tra trước và giữ nguyên.

```bash
python download_hdc.py --steps 3 7 13
python download_hdc.py
python download_hdc.py --verify-only
```

### Thực nghiệm trong notebook chính

[Notebook chính](CuoiKi_CV.ipynb) ghi lại nhiều lần thử và các cách khôi phục sau khi ngắt phiên. **Chạy theo từng phần** để tránh huấn luyện lại hoặc ghi đè kết quả đã có. Bản đăng giữ các ô mã thí nghiệm, bỏ thông tin phiên và các thông báo lỗi cũ.

- **Chuẩn bị** — Đặt bản sao thư mục `HDC2021` trong `MyDrive` của bạn. Notebook sử dụng `/content/drive/MyDrive/HDC2021`. Đặt các ZIP trực tiếp trong thư mục đó và giữ nguyên tên. Không cần giải nén. Có thể dùng `--out` để chỉ định nơi lưu ZIP.
- **Đọc kết quả đã lưu** — Chạy ô “7. Xem lại kết quả đã lưu” ở cuối notebook. Có thể mở trực tiếp [bảng chi tiết](HDC2021/training_results/evaluation_epoch9/ocr_25pct_otsu/chi_tiet.csv) mà không tải ZIP ảnh gốc.
- **Đánh giá lại 480 cặp** — Dùng 12 ZIP, thư mục `csv` và checkpoint epoch 9. Chạy các ô “1. Đánh giá sau huấn luyện”, “2. Nạp U-Net”, “3. Đối chứng” và “5. Đánh giá 480 cặp”. Để tính mới hoàn toàn, bắt đầu với một bản sao chỉ có dữ liệu và checkpoint. Ô 5 sẽ dùng lại kết quả từng ảnh nếu đã có thư mục `ocr_25pct_otsu/samples_v1`.
- **Huấn luyện tiếp** — Với ít nhất một checkpoint và đủ dữ liệu, dùng ô có mục “TỰ ĐỘNG TÌM CHECKPOINT MỚI NHẤT”. Khi đã có epoch 10 và mục tiêu vẫn là 10, ô này không huấn luyện thêm. Để học từ đầu, dùng thư mục riêng chỉ chứa CSV và ZIP, chạy các ô tạo DataLoader, chạy phần định nghĩa `UNetNho` trước dòng nạp epoch 3, rồi chạy ô huấn luyện epoch 1 và ô tự khôi phục.
- **Phân biệt kết quả** — Các CSV nằm ngay trong `evaluation_epoch9/` thuộc lượt thử trước trên 122 cặp. Bảng dưới đây lấy từ thư mục con `ocr_25pct_otsu/`, đủ 480 cặp.

## Kết quả trên tập xác thực

U-Net thu gọn dùng sáu lớp tích chập và học phần hiệu chỉnh cộng vào ảnh mờ. Mô hình học 10 epoch với PyTorch trên CPU, mỗi batch gồm 4 cặp vùng ảnh 256 × 256 pixel. Hàm mất mát là L1, bộ tối ưu Adam có tốc độ học 0,001. Epoch 9 có MAE xác thực thấp nhất khi huấn luyện (0,133735).

| Phương pháp | MAE ↓ | PSNR (dB) ↑ | SSIM ↑ | CER (%) ↓ | WER (%) ↓ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ảnh mờ | 0,1589 | 11,6481 | 0,3331 | 72,09 | 119,09 |
| Unsharp Mask | 0,1694 | 11,4258 | 0,1873 | 75,27 | 147,90 |
| Wiener | 0,1561 | 11,6373 | 0,4234 | 78,79 | 173,34 |
| U-Net, epoch 9 | 0,1340 | 12,8618 | 0,4976 | 76,35 | 164,38 |
| Ảnh rõ tham chiếu | — | — | — | 5,09 | 34,69 |

MAE, PSNR và SSIM so sánh vùng giữa 256 × 256 pixel với ảnh rõ. Phép đo OCR dùng cả trang sau khi thu nhỏ còn 25% mỗi chiều và tách nền bằng Otsu. CER và WER tính tổng số phép sửa trên tổng số ký tự hoặc từ tham chiếu. WER có thể vượt 100% khi nhận dạng sinh nhiều từ thừa. Đây là kết quả trên tập xác thực, chưa kiểm chứng trên một tập tài liệu tiếng Việt độc lập.

## Nguồn dữ liệu

Markus Juvonen, Samuli Siltanen và Fernando Silva de Moura (2021). [Helsinki Deblur Challenge 2021 open photographic dataset, phiên bản 1.1](https://doi.org/10.5281/zenodo.4916176). Zenodo. Giấy phép dữ liệu [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Dự án sử dụng Step 1 và các Step từ 3 đến 13. Các hình so sánh là vùng cắt và phiên bản đã xử lý từ ảnh của bộ dữ liệu này.
