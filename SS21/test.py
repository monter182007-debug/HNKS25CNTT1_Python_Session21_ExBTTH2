# test_highlands.py
import pytest
import pos_logic
from pos_logic import calculate_total, add_to_order, InvalidQuantityError

def test_calculate_total():
    pos_logic.current_order = [
        {"code": "P1", "name": "Phin Sữa Đá", "price": 35000, "quantity": 2}, # 70.000
        {"code": "F1", "name": "Freeze Trà Xanh", "price": 55000, "quantity": 1} # 55.000
    ]
    total = calculate_total()
    assert total == 125000

def test_invalid_quantity():
    with pytest.raises(InvalidQuantityError):
        add_to_order("P1", -1)