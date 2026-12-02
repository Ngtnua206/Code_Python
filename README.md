# Text Cleaner & Contact Extractor

Project Python dòng lệnh nhỏ để luyện các kỹ năng xử lý dữ liệu văn bản trong yêu cầu tuyển dụng: Python Core, OOP, cấu trúc dữ liệu, thuật toán, Regex, chuẩn hóa, kiểm thử và xử lý dữ liệu đầu vào bất thường.

## Yêu cầu

- Python 3.10 trở lên
- Không cần cài thư viện bên ngoài

## Chạy thử

Chạy các lệnh từ thư mục gốc của project:

```powershell
python -m text_toolkit analyze sample.txt --top 5
python -m text_toolkit extract sample.txt --kind emails
python -m text_toolkit extract sample.txt --kind phones
python -m text_toolkit clean sample.txt cleaned.txt
python -m unittest discover -s tests -v
```

Các file đầu vào cần được mã hóa UTF-8.

## Chức năng

- `analyze`: đếm dòng, từ, ký tự (không tính ký tự xuống dòng) và thống kê từ xuất hiện nhiều nhất.
- `clean`: chuẩn hóa Unicode về NFC, gộp khoảng trắng ngang và xóa khoảng trắng thừa ở đầu/cuối dòng; giữ nguyên dòng trống và kiểu xuống dòng của từng dòng.
- `extract --kind emails`: tìm địa chỉ email bằng Regex và loại kết quả trùng không phân biệt chữ hoa/thường.
- `extract --kind phones`: tìm số điện thoại Việt Nam, kiểm tra độ dài, chuẩn hóa thành dạng `+84...` và loại số trùng.

Các lệnh đọc đầu vào lần lượt theo dòng. Thống kê từ dùng `Counter` nên bộ nhớ phụ thuộc số từ riêng biệt; trích xuất giữ các kết quả duy nhất để loại trùng. Lệnh `clean` cũng giữ nguyên kiểu xuống dòng của file đầu vào.

## Những kiến thức có thể thực hành

| Thành phần | Kiến thức |
| --- | --- |
| `text_toolkit/core.py` | Hàm, lớp, dataclass, Regex, Unicode, generator, `Counter` |
| `text_toolkit/cli.py` | Đối số dòng lệnh, `Path`, đọc/ghi file, xử lý lỗi |
| `tests/test_core.py` | Unit test và các trường hợp rỗng, dữ liệu trùng, Unicode, dữ liệu không hợp lệ |

Đây là project thực hành, không thay thế bộ kiểm tra email/số điện thoại chuyên dụng cho sản phẩm thực tế.
