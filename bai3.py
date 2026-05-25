# PHẦN 1: PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# 1. Phân tích Input / Output
# Input: * Chuỗi thô raw_data chứa thông tin của nhiều nhân viên, phân tách nhau bởi dấu gạch đứng |.
# Mỗi nhân viên gồm 4 trường thông tin phân tách nhau bằng dấu chấm phẩy ;: Mã ID; Họ tên; Số điện thoại; Phòng ban.
# Dữ liệu nhập vào từ bàn phím khi người dùng tương tác với Menu (lựa chọn chức năng, mã ID cần tìm kiếm).
# Output:
# Giao diện console hiển thị menu 4 chức năng.
# Báo cáo dạng bảng được căn lề chuẩn hóa (sử dụng f-string) hiển thị danh sách nhân viên đã được làm sạch và xử lý bảo mật số điện thoại.
# Kết quả tìm kiếm nhân viên theo ID hoặc thông báo lỗi nếu không tìm thấy / nhập sai định dạng.
# 2. Đề xuất giải pháp & Các hàm/phương thức xử lý
# Để đảm bảo code sạch, dễ bảo trì và giải quyết triệt để các Edge Cases (Bẫy dữ liệu), chương trình sẽ được chia thành các hàm chức năng riêng biệt:
# .split(): Dùng để tách chuỗi lớn thành các nhân viên (|) và tách thông tin chi tiết từng nhân viên (;).
# .strip(): Loại bỏ toàn bộ khoảng trắng thừa ở đầu và cuối chuỗi dữ liệu thô sau khi tách.
# .upper(): Chuẩn hóa ID và Phòng ban thành chữ in hoa toàn bộ.
# .title(): Chuẩn hóa Họ tên (viết hoa chữ cái đầu của mỗi từ).
# .replace("-", ""): Loại bỏ dấu gạch ngang trong số điện thoại trước khi kiểm tra tính hợp lệ.
# .isdigit(): Kiểm tra số điện thoại sau khi bỏ dấu - có hoàn toàn là ký tự số hay không.
# 3. Thiết kế luồng chương trình 
# HÀM phan_tich_va_chuan_hoa_du_lieu(raw_data):
#     Khởi tạo danh_sach_nhan_vien = []
#     Tách chuỗi raw_data bằng ký tự "|" -> danh sách các chuỗi nhân viên thô
#     VỚI mỗi chuỗi nhân viên thô TRONG danh sách:
#         Nếu chuỗi rỗng -> Bỏ qua
#         Tách chuỗi nhân viên bằng ký tự ";" -> danh sách các thuộc tính thô
#         Nếu số lượng thuộc tính không bằng 4 -> Bỏ qua (hoặc xử lý lỗi)
        
#         id = thuộc_tính[0].strip().upper()
#         ho_ten = thuộc_tính[1].strip().title()
#         sdt_tho = thuộc_tính[2].strip()
#         phong_ban = thuộc_tính[3].strip().upper()
        
#         # Xử lý Số điện thoại (Bẫy 1)
#         sdt_sach = sdt_tho.replace("-", "")
#         NẾU sdt_sach.isdigit() LÀ TRUE:
#             sdt_hien_thi = "******" + sdt_sach[6:]
#         HOẶC NẾU sdt_sach rỗng hoặc chứa ký tự khác:
#             sdt_hien_thi = "Invalid Format"
            
#         Lưu {id, ho_ten, sdt_hien_thi, phong_ban} vào danh_sach_nhan_vien
#     TRẢ VỀ danh_sach_nhan_vien

# HÀM main():
#     data_da_xu_ly = []
#     VÒNG LẶP VÔ HẠN:
#         In Menu Chức năng (1-4)
#         Nhập lua_chon từ người dùng
#         NẾU lua_chon không phải số từ 1 đến 4:
#             In "Lựa chọn không hợp lệ, vui lòng nhập lại!" (Bẫy 3)
#             Tiếp tục vòng lặp
            
#         NẾU lua_chon == 1:
#             In raw_data
#         NẾU lua_chon == 2:
#             data_da_xu_ly = phan_tich_va_chuan_hoa_du_lieu(raw_data)
#             In bảng báo cáo dùng f-string căn lề
#         NẾU lua_chon == 3:
#             Nhập id_tim_kiem từ bàn phím
#             id_tim_kiem = id_tim_kiem.strip().upper() (Bẫy 2)
#             Nếu data_da_xu_ly rỗng -> Tự động chạy chuẩn hóa trước
#             Tìm kiếm id_tim_kiem trong data_da_xu_ly
#             Nếu thấy -> In thông tin nhân viên dạng bảng
#             Nếu không thấy -> In "Không tìm thấy nhân viên"
#         NẾU lua_chon == 4:
#             In "Thoát chương trình"
#             DỪNG VÒNG LẶP
# PHẦN 2: TRIỂN KHAI
# Chuỗi dữ liệu gốc từ hệ thống CRM cũ
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

def chuan_hoa_he_thong_du_lieu(chuoi_goc):
    """
    Hàm phân tách, làm sạch và chuẩn hóa toàn bộ dữ liệu thô.
    Trả về một danh sách các dictionary chứa thông tin nhân viên đã xử lý.
    """
    danh_sach_nhan_vien = []
    
    chuoi_nhan_vien_list = chuoi_goc.split('|')
    
    for item in chuoi_nhan_vien_list:
        if not item.strip():
            continue
            
        thong_tin_tho = item.split(';')
        
        if len(thong_tin_tho) == 4:
            ma_id = thong_tin_tho[0].strip().upper()
            
            ho_ten = thong_tin_tho[1].strip().title()
            
            sdt_tho = thong_tin_tho[2].strip()
            sdt_sach = sdt_tho.replace("-", "")
            
            if sdt_sach.isdigit():
                sdt_chuan_hoa = "******" + sdt_sach[6:]
            else:
                sdt_chuan_hoa = "Invalid Format"
                
            phong_ban = thong_tin_tho[3].strip().upper()
            
            nhan_vien_dict = {
                "id": ma_id,
                "ho_ten": ho_ten,
                "sdt": sdt_chuan_hoa,
                "phong_ban": phong_ban
            }
            danh_sach_nhan_vien.append(nhan_vien_dict)
            
    return danh_sach_nhan_vien


def in_bao_cao_dang_bang(danh_sach_nhan_vien):
    """
    Hàm hiển thị danh sách nhân viên dưới dạng bảng trực quan, căn lề bằng f-string.
    """
    print(f"\n{'='*70}")
    print(f"{'BÁO CÁO THÔNG TIN NHÂN VIÊN ĐÃ CHUẨN HÓA':^70}")
    print(f"{'='*70}")
    print(f"{'Mã ID':<12} | {'Họ và Tên':<22} | {'Số Điện Thoại':<16} | {'Phòng Ban':<12}")
    print(f"{'-'*12}-+-{'-'*22}-+-{'-'*16}-+-{'-'*12}")
    
    for nv in danh_sach_nhan_vien:
        print(f"{nv['id']:<12} | {nv['ho_ten']:<22} | {nv['sdt']:<16} | {nv['phong_ban']:<12}")
    print(f"{'='*70}\n")


def chuong_trinh_chinh():
    """
    Luồng điều khiển chính của chương trình Console.
    """
    du_lieu_da_chuan_hoa = []
    
    while True:
        print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
        print("1. Hiển thị chuỗi dữ liệu gốc")
        print("2. Chuẩn hóa dữ liệu và in báo cáo")
        print("3. Tìm kiếm nhân viên theo mã ID")
        print("4. Thoát chương trình")
        
        lua_chon = input("Nhập lựa chọn của bạn (1-4): ").strip()
        
        if lua_chon not in ['1', '2', '3', '4']:
            print("\n[LỖI] Lựa chọn không hợp lệ, vui lòng nhập lại!\n")
            continue
            
        if lua_chon == '1':
            print(f"\n--- Chuỗi dữ liệu gốc (raw_data) ---")
            print(raw_data)
            print(f"{'-'*40}\n")
            
        elif lua_chon == '2':
            du_lieu_da_chuan_hoa = chuan_hoa_he_thong_du_lieu(raw_data)
            in_bao_cao_dang_bang(du_lieu_da_chuan_hoa)
            
        elif lua_chon == '3':
            id_tim_kiem = input("Nhập mã nhân viên cần tìm (ví dụ: emp-002): ")
            
            id_tim_kiem_chuan = id_tim_kiem.strip().upper()
            
            if not du_lieu_da_chuan_hoa:
                du_lieu_da_chuan_hoa = chuan_hoa_he_thong_du_lieu(raw_data)
                
            nhan_vien_tim_thay = None
            for nv in du_lieu_da_chuan_hoa:
                if nv['id'] == id_tim_kiem_chuan:
                    nhan_vien_tim_thay = nv
                    break
            
            if nhan_vien_tim_thay:
                print(f"\n--- Kết quả tìm kiếm cho ID '{id_tim_kiem_chuan}' ---")
                print(f"{'Mã ID':<12} | {'Họ và Tên':<22} | {'Số Điện Thoại':<16} | {'Phòng Ban':<12}")
                print(f"{'-'*12}-+-{'-'*22}-+-{'-'*16}-+-{'-'*12}")
                print(f"{nhan_vien_tim_thay['id']:<12} | {nhan_vien_tim_thay['ho_ten']:<22} | {nhan_vien_tim_thay['sdt']:<16} | {nhan_vien_tim_thay['phong_ban']:<12}")
                print(f"{'-'*70}\n")
            else:
                print(f"\nKhông tìm thấy nhân viên nào khớp với mã '{id_tim_kiem}'\n")
                
        elif lua_chon == '4':
            print("\nThoát chương trình. Cảm ơn bạn đã sử dụng hệ thống!")
            break

if __name__ == "__main__":
    chuong_trinh_chinh()