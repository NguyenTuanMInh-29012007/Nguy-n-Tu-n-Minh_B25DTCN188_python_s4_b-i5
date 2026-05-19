total_price = 0
count = 0
count_invoice = 0
input_continue = 'c'

while input_continue == 'c' or input_continue == 'C':
    count += 1
    price = int(input(f"Khách hàng {count} - Nhập giá trị hóa đơn: "))
    
    # Tổng doanh thu
    total_price += price

    # đếm số hóa đơn lớn hơn 1.000.000
    if price >= 1000000:
        count_invoice += 1


    input_continue = input("Bạn có muốn nhập tiếp không? (c/k): ")
    print("--------------------------------")
else:
    if(input_continue == 'k' or input_continue == 'K'):
        print("Cảm ơn bạn đã sử dụng dịch vụ!")
        



# Tỉ lệ hóa đơn
if count_invoice > 0:
    invoice_ratio = float((count_invoice / count)*100)
else:
    invoice_ratio = 0



print("------ BÁO CÁO DOANH THU CUỐI NGÀY RIKEEI STORE ------")
print(f"- Tổng số hóa đơn đã xử lý: {count} hóa đơn")
print(f"- Tổng doanh thu ngày hôm nay: {total_price} VND")
print(f"- Số hóa đơn lớn (>= 1.000.000): {count_invoice} hóa đơn")
print(f"- Tỷ lệ hóa đơn lớn đạt: {invoice_ratio}% trên tổng số đơn hàng")
print("------------------------------------------------------")