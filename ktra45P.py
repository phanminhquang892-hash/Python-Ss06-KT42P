# Bài 1
print("=============== Bài 1 ==============")
quantity = int(input("Nhập số lượng tồn kho: "))

if quantity >= 50:
    print("Tình trạng: Hàng đầy kho")
elif quantity >= 10:
    print("Tình trạng: Mức an toàn")
else:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")
    

# Bài 2
print("=============== Bài 2  ==============")
total_product_error = 0
while True:
    total_error = int(input("Nhập số lượng hàng lỗi: "))
    
    if total_error == -1:
        break
    
    total_product_error += total_error
print(f"Tổng số hàng lỗi thu hồi trong ngayf là: {total_product_error}")
    
    
# Bài 3
print("=============== Bài 3  ==============")  
total_product = 100

while True:
    total_out_product = int(input("Nhập số lượng muốn xuất: "))

    if total_out_product < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")
    elif total_out_product > total_product:
        print("Kho không đủ hàng, vui lòng nhập lại!")
    else:
        total_product -= total_out_product
        print("=> Xuất kho thành công!")
        print(f"Tồn kho còn lại: {total_product}")
        break
        


        