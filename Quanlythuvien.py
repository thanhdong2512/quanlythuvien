class Sach:
    def __init__(self, ma_sach, tieu_de, tac_gia, nam_xuat_ban, tinh_trang="Có sẵn"):
        self.ma_sach = ma_sach
        self.tieu_de = tieu_de
        self.tac_gia = tac_gia
        self.nam_xuat_ban = nam_xuat_ban
        self.tinh_trang = tinh_trang

    def hien_thi_thong_tin(self):
        print(f"Mã sách: {self.ma_sach}")
        print(f"Tiêu đề: {self.tieu_de}")
        print(f"Tác giả: {self.tac_gia}")
        print(f"Năm xuất bản: {self.nam_xuat_ban}")
        print(f"Tình trạng: {self.tinh_trang}")

    def cap_nhat_tinh_trang(self, tinh_trang_moi):
        TRANG_THAI_HOP_LE = ["Có sẵn", "Đang mượn", "Đang sửa chữa"]
        if tinh_trang_moi in TRANG_THAI_HOP_LE:
            self.tinh_trang = tinh_trang_moi
            print(f"Tình trạng sách '{self.tieu_de}' (Mã: {self.ma_sach}) đã được cập nhật thành '{tinh_trang_moi}'.")
            return True
        else:
            print(f"Lỗi: Tình trạng '{tinh_trang_moi}' không hợp lệ. Các trạng thái hợp lệ là: {', '.join(TRANG_THAI_HOP_LE)}.")
            return False
class ThuVien:
    def __init__(self, ten_thu_vien):
        self.ten_thu_vien = ten_thu_vien
        self.danh_sach_sach = []

    def them_sach(self, sach):
        for s in self.danh_sach_sach: 
            if s.ma_sach == sach.ma_sach:
                print(f"Lỗi: Sách có mã '{sach.ma_sach}' đã tồn tại trong thư viện '{self.ten_thu_vien}'.")
                return False 
        self.danh_sach_sach.append(sach) 
        print(f"Đã thêm sách '{sach.tieu_de}' (Mã: {sach.ma_sach}) vào thư viện '{self.ten_thu_vien}'.")
        return True 

    def tim_sach(self, tu_khoa, theo_truong="tieu_de"):
        sach_tim_thay = []
        tu_khoa = tu_khoa.lower() 

        for sach in self.danh_sach_sach:
            if theo_truong == "tieu_de":
                if tu_khoa in sach.tieu_de.lower():
                    sach_tim_thay.append(sach)
            elif theo_truong == "tac_gia":
                if tu_khoa in sach.tac_gia.lower():
                    sach_tim_thay.append(sach)
            elif theo_truong == "ma_sach":
                
                if tu_khoa == sach.ma_sach.lower():
                    sach_tim_thay.append(sach)
            else:
                print(f"Lỗi: Trường tìm kiếm '{theo_truong}' không hợp lệ. Chỉ chấp nhận 'tieu_de', 'tac_gia', 'ma_sach'.")
                return [] 

        if not sach_tim_thay:
            print(f"Không tìm thấy sách nào với từ khóa '{tu_khoa}' theo trường '{theo_truong}'.")
        return sach_tim_thay

    def cho_muon_sach(self, ma_sach):
        
        sach_can_muon = None
        for sach in self.danh_sach_sach:
            if sach.ma_sach == ma_sach:
                sach_can_muon = sach
                break

        if sach_can_muon:
            if sach_can_muon.tinh_trang == "Có sẵn":
                sach_can_muon.cap_nhat_tinh_trang("Đang mượn") # Gọi phương thức cập nhật tình trạng của sách
                print(f"Sách '{sach_can_muon.tieu_de}' (Mã: {ma_sach}) đã được cho mượn.")
                return True
            else:
                print(f"Sách '{sach_can_muon.tieu_de}' (Mã: {ma_sach}) hiện không có sẵn để mượn. Tình trạng: {sach_can_muon.tinh_trang}.")
                return False
        else:
            print(f"Không tìm thấy sách có mã '{ma_sach}' trong thư viện.")
            return False

    def tra_sach(self, ma_sach):
        sach_can_tra = None
        for sach in self.danh_sach_sach:
            if sach.ma_sach == ma_sach:
                sach_can_tra = sach
                break

        if sach_can_tra:
            if sach_can_tra.tinh_trang == "Đang mượn":
                sach_can_tra.cap_nhat_tinh_trang("Có sẵn") 
                print(f"Sách '{sach_can_tra.tieu_de}' (Mã: {ma_sach}) đã được trả.")
                return True
            else:
                print(f"Sách '{sach_can_tra.tieu_de}' (Mã: {ma_sach}) hiện không ở trạng thái 'Đang mượn' để trả. Tình trạng: {sach_can_tra.tinh_trang}.")
                return False
        else:
            print(f"Không tìm thấy sách có mã '{ma_sach}' trong thư viện.")
            return False

    def liet_ke_tat_ca_sach(self):
        print(f"\n--- Danh sách sách trong {self.ten_thu_vien} ---")
        if not self.danh_sach_sach: 
            print("Thư viện trống. Chưa có sách nào.")
            return

        for sach in self.danh_sach_sach:
            sach.hien_thi_thong_tin() 
            print("-" * 30) 
def main():
    thu_vien_quoc_gia = ThuVien("Thư viện Quốc gia Việt Nam")
    sach1 = Sach("ISBN001", "Lập trình Python cơ bản", "Nguyễn Văn A", 2022)
    sach2 = Sach("ISBN002", "Khoa học dữ liệu với Python", "Trần Thị B", 2023)
    sach3 = Sach("ISBN003", "Trí tuệ nhân tạo nhập môn", "Lê Văn C", 2021)
    sach4 = Sach("ISBN004", "Giải thuật và cấu trúc dữ liệu", "Nguyễn Văn A", 2020)

    thu_vien_quoc_gia.them_sach(sach1)
    thu_vien_quoc_gia.them_sach(sach2)
    thu_vien_quoc_gia.them_sach(sach3)
    thu_vien_quoc_gia.them_sach(sach4)
    thu_vien_quoc_gia.them_sach(sach1)

    thu_vien_quoc_gia.liet_ke_tat_ca_sach()

    print("\n--- KIỂM TRA CHỨC NĂNG MƯỢN/TRẢ SÁCH ---")
    thu_vien_quoc_gia.cho_muon_sach("ISBN001") 
    thu_vien_quoc_gia.cho_muon_sach("ISBN001") 
    thu_vien_quoc_gia.cho_muon_sach("ISBN999") 

    thu_vien_quoc_gia.tra_sach("ISBN001") 
    thu_vien_quoc_gia.tra_sach("ISBN001") 
    thu_vien_quoc_gia.tra_sach("ISBN999") 
   
    print("\n--- KIỂM TRA CẬP NHẬT TÌNH TRẠNG SÁCH ---")
    sach_can_cap_nhat = thu_vien_quoc_gia.tim_sach("ISBN002", "ma_sach")
    if sach_can_cap_nhat: 
        if sach_can_cap_nhat[0].cap_nhat_tinh_trang("Đang sửa chữa"):
            sach_can_cap_nhat[0].hien_thi_thong_tin()
        sach_can_cap_nhat[0].cap_nhat_tinh_trang("Tình trạng sai") 
    else:
        print("Không tìm thấy sách để cập nhật tình trạng.")

    print("\n--- KIỂM TRA TÌM KIẾM SÁCH ---")
    ket_qua_tim_kiem = thu_vien_quoc_gia.tim_sach("python", "tieu_de")
    if ket_qua_tim_kiem:
        print("Các sách tìm thấy theo tiêu đề 'python':")
        for sach in ket_qua_tim_kiem:
            sach.hien_thi_thong_tin()
            print("-" * 20)

    ket_qua_tim_kiem_tac_gia = thu_vien_quoc_gia.tim_sach("nguyen van a", "tac_gia")
    if ket_qua_tim_kiem_tac_gia:
        print("\nCác sách tìm thấy theo tác giả 'nguyen van a':")
        for sach in ket_qua_tim_kiem_tac_gia:
            sach.hien_thi_thong_tin()
            print("-" * 20)

    ket_qua_tim_kiem_ma = thu_vien_quoc_gia.tim_sach("ISBN003", "ma_sach")
    if ket_qua_tim_kiem_ma:
        print("\nSách tìm thấy theo mã 'ISBN003':")
        ket_qua_tim_kiem_ma[0].hien_thi_thong_tin()
    thu_vien_quoc_gia.tim_sach("Sách không tồn tại") 
    thu_vien_quoc_gia.liet_ke_tat_ca_sach()

if __name__ == "__main__":
    main()