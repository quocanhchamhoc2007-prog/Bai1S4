money = int(input("Nhập tổng tiền hoá đơn ban đầu"))
if money >= 500000 :
    giamgia = money * 0.1 
else :
    giamgia = 0 
tong_tien = money - giamgia 
print(f"--- Hoá đơn thanh toán rikkri store")
print(f"số tiền được giảm giá {giamgia}")
print(f"tổng số tiền khách trả :{tong_tien}")          