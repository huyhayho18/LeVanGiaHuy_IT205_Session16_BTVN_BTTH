blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]
def blood_inventory_split(blood_inventory):
    new_list_user = []
    for value in blood_inventory:
        list_split = value.split("-")
        if "" in list_split:
            find_index_empty = list_split.index("")
            list_split[find_index_empty - 1] = list_split[find_index_empty - 1] + "-"
            list_split.pop(find_index_empty)
        new_format_user = ",".join(list_split)
        new_list_user.append(new_format_user)
    return new_list_user

def display_inventory(inventory):
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return 
    
    print("--- DANH SÁCH KHO MÁU ---")
    print("Mã Túi | Người Hiến       | Nhóm Máu | Thể Tích | Ngày Hết Hạn")
    print("--------------------------------------------------------------")
    processed = blood_inventory_split(inventory)
    total = 0
    for bag in processed:
        parts = bag.split(",")
        total += int(parts[3])
        print(f"{parts[0]:<7}| {parts[1]:<18}| {parts[2]:<10}| {parts[3]+' ml':<10}| {parts[4]}")
    print("--------------------------------------------------------------")
    print(f"Tổng thể tích máu trong kho: {total} ml")

def add_blood_bag(inventory):
    print("--- NHẬP TÚI MÁU MỚI ---")
    id = input("Nhập mã túi máu mới: ").strip().upper()
    if not id:
        print("Lỗi: Mã túi máu không được để trống!")
        return
    for bag in inventory:
        if bag.split("-")[0] == id:
            print(f"Lỗi: Mã túi máu {id} đã tồn tại! Vui lòng nhập mã khác.")
            return
    name = input("Nhập tên người hiến: ").strip().title()
    if not name:
        print("Lỗi: Tên người hiến không được để trống!")
        return
 
    blood = input("Nhập nhóm máu: ").strip().upper()
    if not blood:
        print("Lỗi: Nhóm máu không được để trống!")
        return
    volume = input("Nhập thể tích (ml): ").strip()
    if int(volume) <= 0:
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return
    date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()
    if not date:
        print("Lỗi: Ngày hết hạn không được để trống!")
        return

    new_bag = "-".join([id, name, blood,volume, date])
    inventory.append(new_bag)
    print(f"\nThành công: Đã nhập túi máu {id} vào kho!")

def update_expiry(inventory):
    print("--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    if not id:
        print("Lỗi: Mã túi máu không được để trống!")
        return
 
    for i, bag in enumerate(inventory):
        parts = bag.split("-")
        if parts[0] == id:
            new_date = input("Nhập ngày hết hạn mới: ").strip()
            if not new_date:
                print("\nLỗi: Ngày hết hạn không được để trống!")
                return
            parts[4] = new_date
            inventory[i] = "-".join(parts)
            print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {id}!")
            return
    print(f"Lỗi: Không tìm thấy túi máu {id} trong kho!")

def del_blood_bag(inventory):
    print("--- XUẤT / HỦY TÚI MÁU ---")
    id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    if not id:
        print("Lỗi: Mã túi máu không được để trống!")
        return
    for bag in inventory:
        if bag.split("-")[0] == id:
            inventory.remove(bag)
            print(f"\nThành công: Đã xuất túi máu {id} khỏi kho!")
            return
    print(f"Lỗi: Không tìm thấy túi máu {id} trong kho!")

if __name__ == "__main__":
    while True:
        choice = int(input("""=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình 
======================================== 
Chọn chức năng (1-5): """)) 
        
        match choice:
            case 1:
                display_inventory(blood_inventory)
            case 2:
                add_blood_bag(blood_inventory)
            case 3:
                update_expiry(blood_inventory)
            case 4:
                del_blood_bag(blood_inventory)
            case 5:
                print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")