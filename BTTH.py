blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",  # Hãy chắc chắn ở đây là: chữ A, dấu trừ (nhóm máu), dấu trừ (phân cách), rồi đến 350
    "BL003-Le Van C-AB+-250-20/10/2026"
]

def display_inventory(inventory):
    print("\n--- DANH SÁCH KHO MÁU ---")
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print(f"{'Mã Túi':<7} | {'Người Hiến':<16} | {'Nhóm Máu':<8} | {'Thể Tích':<8} | {'Ngày Hết Hạn'}")
    print("-" * 62)

    total_volume = 0
    for item in inventory:
        data = item.split('-')
        bag_id = data[0]
        donor = data[1]
        blood_type = data[2]
        volume = int(data[3])
        expiry = data[4]

        total_volume += volume

        print(f"{bag_id:<7} | {donor:<16} | {blood_type:<8} | {volume:<2} ml   | {expiry}")

    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")

def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    
    bag_id = input("Nhập mã túi máu mới: ").strip().upper()
    if not bag_id:
        print("\nMã túi máu không được để trống!")
        return

    for item in inventory:
        if item.split('-')[0] == bag_id:
            print(f"\nMã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
            return

    donor = input("Nhập tên người hiến: ").strip()
    if not donor:
        print("\nTên người hiến không được để trống!")
        return
    donor = donor.title() 

    blood_type = input("Nhập nhóm máu: ").strip().upper()
    if not blood_type:
        print("\nNhóm máu không được để trống!")
        return

    volume_str = input("Nhập thể tích (ml): ").strip()
    if not volume_str.isdigit(): 
        print("\nThể tích phải là số nguyên lớn hơn 0!")
        return
    
    volume = int(volume_str)
    if volume <= 0:
        print("\nThể tích phải là số nguyên lớn hơn 0!")
        return

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()
    if not expiry:
        print("\nNgày hết hạn không được để trống!")
        return

    new_bag_data = [bag_id, donor, blood_type, str(volume), expiry]
    new_bag_string = "-".join(new_bag_data)
    inventory.append(new_bag_string)
    
    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")

def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    search_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    
    if not search_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for i in range(len(inventory)):
        data = inventory[i].split('-')
        
        if data[0] == search_id:
            new_expiry = input("Nhập ngày hết hạn mới: ").strip()
            if not new_expiry:
                print("\nLỗi: Ngày hết hạn mới không được để trống!")
                return
            
            data[4] = new_expiry
            inventory[i] = "-".join(data) 
            print(f"\nĐã cập nhật ngày hết hạn cho túi máu {search_id}!")
            return

    print(f"\nKhông tìm thấy túi máu {search_id} trong kho!")

def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    search_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    
    if not search_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for i in range(len(inventory)):
        if inventory[i].split('-')[0] == search_id:
            inventory.pop(i) 
            print(f"\nThành công: Đã xuất túi máu {search_id} khỏi kho!")
            return

    print(f"\nKhông tìm thấy túi máu {search_id} trong kho!")

def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_inventory(blood_inventory)
        elif choice == "2":
            add_blood_bag(blood_inventory)
        elif choice == "3":
            update_expiry(blood_inventory)
        elif choice == "4":
            remove_blood_bag(blood_inventory)
        elif choice == "5":
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

main()