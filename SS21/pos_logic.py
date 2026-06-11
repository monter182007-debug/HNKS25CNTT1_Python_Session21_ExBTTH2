import logging
# Ham logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding="utf-8"
)
# Du lieu ban 
DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
    }        

current_order = [] 

# 2. Định nghĩa các ngoại lệ tùy chỉnh (Custom Exceptions)
class ItemNotFoundError(Exception):
    """Ngoại lệ xảy ra khi mã đồ uống không tồn tại trong thực đơn."""
    pass

class InvalidQuantityError(Exception):
    """Ngoại lệ xảy ra khi số lượng đặt món nhỏ hơn hoặc bằng 0."""
    pass
# Ham validate drink_code
def check_drink_code(drink_code):
    clean_code = drink_code.strip().upper()
    if clean_code not in DRINK_MENU:
        logging.warning(f"ItemNotFoundError - Code: {drink_code}")
        raise ItemNotFoundError
    return clean_code
# Ham in chuc nang 1
def view_menu():
    print("===  Xem thực đơn ===")
    for code, details in DRINK_MENU.items():
        name = details["name"]
        price = details["price"]
        print(f"[{code}] - {name} - {price:,} VNĐ")

# Ham in chuc nang 2
def add_to_order(clean_code,quantity):    
    if quantity <=0:
        logging.warning(f"InvalidQuantityError - Quantity: {quantity}")
        raise InvalidQuantityError
    
    # Hop le them vao
    drink_info = DRINK_MENU[clean_code]
    order_item={
        "code": clean_code,
        "name": drink_info["name"],
        "price": drink_info["price"],
        "quantity": quantity
    }
    current_order.append(order_item)
    logging.info(f"Added {quantity} of {clean_code} to order")
    print(f"Đã thêm {quantity} x {drink_info['name']} vào giỏ hàng.")
# Ham tinh tong
def calculate_total():
    total = 0
    for item in current_order:
        total += item["price"] * item["quantity"]
    return total