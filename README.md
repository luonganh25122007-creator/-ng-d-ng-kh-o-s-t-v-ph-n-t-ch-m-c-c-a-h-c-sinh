# Ứng dụng Khảo sát, Phân tích Đa chiều và Gợi ý Giảm Căng thẳng cho Sinh viên

Ứng dụng web xây dựng bằng **Python**, **Streamlit**, **Pandas** và **Plotly** nhằm hỗ trợ khảo sát mức độ căng thẳng của sinh viên theo nhiều chiều cạnh, phân tích nhóm nguyên nhân nổi bật, đưa ra gợi ý điều chỉnh phù hợp và cung cấp khu vực quản trị dữ liệu bảo mật.

## 1. Mục tiêu và ý nghĩa ứng dụng
- **Đánh giá có chiều sâu:** Không chỉ dừng ở mức đánh giá tổng quát cao hay thấp, ứng dụng phân tách căng thẳng thành **4 nhóm khía cạnh** để nhận diện đúng điểm nghẽn của từng người học.
- **Gợi ý hành động thực tế:** Kết hợp mức tổng điểm với nhóm nguyên nhân nổi bật nhất để gợi ý các bước điều chỉnh cụ thể (quản lý thời gian/khối lượng, điều tiết cảm xúc – suy nghĩ, cân bằng kỳ vọng và phục hồi thể chất/giấc ngủ).
- **Hỗ trợ góc nhìn quản lý giáo dục:** Cung cấp bảng tổng hợp, biểu đồ trực quan và khả năng xuất dữ liệu cho người quản trị/nhóm nghiên cứu theo dõi xu hướng áp lực của người học.

## 2. Cấu trúc thang đo và phân tầng điểm số
Bộ khảo sát gồm **15 câu hỏi** theo thang đo Likert **1 – 5 điểm** (tổng điểm từ **15 đến 75 điểm**), chia thành 4 nhóm:
1. **Áp lực học tập & khối lượng công việc (4 câu):** Khối lượng bài tập/đồ án/thi cử, sự trì hoãn/tập trung, lo ngại kết quả học tập và cân bằng lịch trình.
2. **Kỳ vọng bản thân & áp lực xã hội (4 câu):** Kỳ vọng từ gia đình/thầy cô, so sánh đồng trang lứa, tự trách móc khi chưa đạt kỳ vọng và ngại chia sẻ khó khăn.
3. **Phản ứng cảm xúc & khả năng kiểm soát (4 câu):** Bồn chồn/dễ cáu gắt, cảm giác mất kiểm soát, suy nghĩ miên man khi nghỉ ngơi và giảm hứng thú/động lực.
4. **Biểu hiện thể chất & rối loạn sinh hoạt (3 câu):** Giấc ngủ, mệt mỏi/đau nhức cơ thể và rối loạn ăn uống/sinh hoạt.

**Phân tầng mức tổng điểm:**
- **15 – 30 điểm:** Mức độ thấp (cân bằng và thích ứng ổn định).
- **31 – 48 điểm:** Mức độ trung bình (có dấu hiệu tích lũy áp lực, cần điều chỉnh sớm).
- **49 – 62 điểm:** Mức độ cao (quá tải rõ rệt, cần giảm tải và điều chỉnh chủ động).
- **63 – 75 điểm:** Mức độ rất cao (báo động quá tải, ưu tiên phục hồi thể chất/giấc ngủ và tìm kiếm hỗ trợ).

## 3. Cấu trúc dự án
```text
├── app.py              # Ứng dụng chính Streamlit (khảo sát, phân tích, biểu đồ, tab quản trị)
├── requirements.txt    # Danh sách thư viện phụ thuộc
├── stress_data.csv     # Dữ liệu phản hồi khảo sát (tự khởi tạo khi chạy nếu chưa có)
└── README.md           # Tài liệu mô tả và hướng dẫn sử dụng
```

## 4. Quản trị dữ liệu

Trước khi chạy ứng dụng, đặt biến môi trường `ADMIN_PASSWORD`. Tab **Quản lý**
yêu cầu đăng nhập; trạng thái xác thực được giữ trong phiên Streamlit và có thể
kết thúc bằng nút **Đăng xuất**. Chỉ tài khoản đã đăng nhập mới xem thống kê và
tải CSV. CSV được đọc dưới dạng văn bản UTF-8, kiểm tra tiêu đề và cấu trúc trước
khi dùng; lỗi đọc/định dạng được hiển thị thay vì bỏ qua.

Ví dụ trong PowerShell:

```powershell
$env:ADMIN_PASSWORD = "mat-khau-quan-tri"
python -m streamlit run app.py
```

## 5. Kiểm thử

Cài `pytest` nếu môi trường chưa có, sau đó chạy từ thư mục dự án:

```powershell
python -m pip install pytest
python -m pytest -q tests/test_app.py
```