i = 1; total = 0; count_big_bill = 0; count_bill = 0;
while True:
    cus_bill = int(input(f"Khách hàng {i} - Nhập vào giá trị hóa đơn: "))
    count_bill = i;
    continue_choose = input("Có muốn nhập tiếp không? (C/K: ")
    if(continue_choose.lower() == "K"):
        print("Thoát")
        break;
    total += cus_bill;
    count_bill = i;
    if(cus_bill >= 1000000):
        count_big_bill += 1;
    i += 1;
print("--Báo cáo tổng danh thu cuối ngày Rikkei-store--");
print("Tổng hóa đơn đã xử lí:", count_bill);
print("Tổng danh thu ngày hôm nay:", total);
print("Tổng hóa đơn lớn hơn 1 triệu",count_big_bill);
print (f"Ti lệ hoa đơn lớn đạt {(count_big_bill / count_bill)*100}")