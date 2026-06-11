import logging
from pos_logic import (view_menu,add_to_order,check_drink_code,calculate_total,current_order,ItemNotFoundError,InvalidQuantityError)

# Ham in gio hang
def display_order_details():
    print("--- GIỎ HÀNG HIỆN TẠI ---")
    print(f"{'Mã SP':<6} | {'Tên đồ uống':<20} | {'Đơn giá':<8} | {'Số lượng':<8} | {'Thành tiền'}")
    print("-" * 64)
    for item in current_order:
        subtotal = item["price"] * item["quantity"]
        print(f"{item['code']:<6} | {item['name']:<20} | {item['price']:<8} | {item['quantity']:<8} | {subtotal:,} VNĐ")
    print("-" * 64)
    total = calculate_total()
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")
# In menu
def main():
    while True:
        print(""" ========== HIGHLANDS MINI POS ==========
        1. Xem thực đơn
        2. Thêm món vào giỏ
        3. Xem giỏ hàng & Tính tổng tiền
        4. Thanh toán & Xóa giỏ hàng
        5. Thoát ca làm việc
        ======================================== """)
        choice = input("Nhập vào lựa chọn của bạn(1-5): ").strip()

        if choice == "1":
            view_menu()
        elif choice =="2":
            print("=== Thêm món vào giỏ ===")
            # Kiem tra ma
            drink_code = input("Nhập mã đồ uống: ")
            try:
                clean_code = check_drink_code(drink_code)
            except ItemNotFoundError:
                print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
                continue
            # Kiem tra so luong
            quantity_input = input("Nhập số lượng: ")

            try:
                quantity=int(quantity_input)
                add_to_order(clean_code,quantity)
            except ValueError:
                print("Vui lòng nhập số lượng là một số nguyên!")
                logging.error("ValueError - Invalid quantity input")
            except InvalidQuantityError:
               print("Số lượng phải lớn hơn 0!")
        elif choice =="3":
            if not current_order:
                print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2)")
                return
            display_order_details()
        elif choice =="4":
            if not current_order:
                print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2)")
                return
            print("--- THANH TOÁN ---")
            total_amount = calculate_total()
            print(f"Tổng tiền cần thanh toán: {total_amount:,} VNĐ")
            
            confirm = input(f"Xác nhận thanh toán {total_amount:,} VNĐ? (y/n): ").strip().lower()
            if confirm == 'y':
                print("Thanh toán thành công.")
                logging.info("Checkout successful")
                current_order.clear()
                print("Giỏ hàng đã được làm trống.")
            elif confirm == 'n':
                print("Đã hủy thao tác thanh toán. Quay lại menu chính.")
            else:
                print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")

        elif choice =="5":
            logging.info("Cashier logged out. System shutdown.")
            print("Đã thoát ca làm việc. Hẹn gặp lại!")
            break
        else:
            print("Vui lòng chọn từ 1 đến 5")
if __name__ == "__main__":
    main()