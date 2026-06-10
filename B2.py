# 1. Phân tích lỗi 
# Giải thích lỗi IndexError: 
# tuple index out of rangeTại sao "Levi" chạy được: 
# Tuple của "Levi" là ("Levi", 120, 2500). 
# Tuple này có 3 phần tử, tương ứng với các chỉ mục (index) 0, 1, và 2. Do đó, 
# khi gọi r = p[2], chương trình lấy được giá trị 2500 một cách hợp lệ
# .Tại sao "SofM" bị sập: Tuple của "SofM" chỉ là ("SofM", 150). Tuple này bị thiếu dữ liệu MMR nên chỉ có 2 phần tử (index 0 và 1). 
# Khi chương trình cố gắng truy cập phần tử thứ 3 bằng lệnh r = p[2], Python sẽ báo lỗi IndexError vì vượt quá giới hạn (out of range) của Tuple.
# Dự đoán lỗi tiếp theo với "Optimus"Giả sử vòng lặp vượt qua được "SofM" và đến "Optimus"
# ("Optimus", 100, "N/A"). Lúc này, dòng r = p[2] sẽ gán r = "N/A".Chương trình sẽ sập ở dòng tính toán: b = (m * 10) + (int(r) * 0.5).
# Tên lỗi (Exception): ValueError. Lý do là hàm int() không thể ép kiểu một chuỗi ký tự không phải là số (chuỗi "N/A") sang kiểu số nguyên (integer).
# Kỹ năng Debug bằng print()Nếu chèn dòng lệnh print("Đang xử lý:", p) ngay dưới for p in ds:,
# nó sẽ in ra thông tin của tuyển thủ ngay trước khi các lệnh xử lý bên dưới được thực thi.
# Lợi ích: Khi chương trình bị crash, dòng lệnh cuối cùng in ra trên màn hình (trước đống log báo lỗi Traceback đỏ lòm) chính là bản ghi gây ra lỗi.
# Nhờ đó, lập trình viên sẽ lập tức khoanh vùng được dòng dữ liệu "bẩn" 
# (ví dụ: Đang xử lý: ('SofM', 150)) thay vì phải dò tìm thủ công trong hàng ngàn bản ghi.Đánh giá chuẩn Clean Code 
# (Naming Convention)Cách đặt tên biến cũ (ds, p, t, m, r, b) là những cái tên vô nghĩa, gây khó khăn cho việc bảo trì. 
# Theo chuẩn Clean Code, tên biến phải phản ánh đúng dữ liệu mà nó đang chứa. Đề xuất đổi tên như sau:
# ds $\rightarrow$ player_records (Danh sách hồ sơ)p $\rightarrow$ record (Một bản ghi hồ sơ)t $\rightarrow$ name
# (Tên tuyển thủ)m $\rightarrow$ matches (Số trận đã chơi)r $\rightarrow$ mmr (Điểm MMR)b $\rightarrow$ bonus (Tiền thưởng RP)
# 2. Sửa lỗi 


data = [
    ("Levi", 120, 2500),     
    ("SofM", 150),            
    ("Optimus", 100, "N/A")   
]
def calculate_bonus(matches, mmr):
    return (matches * 10) + (int(mmr) * 0.5)
def process_rewards(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")   
    for record in player_records:
        name = record[0]        
        try:
            matches = record[1]
            mmr = record[2] 
            bonus = calculate_bonus(matches, mmr)       
            print(f"Tuyển thủ {name} nhận được {bonus} RP")      
        except IndexError:
            print(f"Tuyển thủ {name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue 
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue 
    print("--- HOÀN TẤT ---")
process_rewards(data)