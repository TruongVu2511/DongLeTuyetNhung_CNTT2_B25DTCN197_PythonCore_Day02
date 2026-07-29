# Dataset orders:
orders = [
    {"id": "DH01", "name": "iPhone 15 Pro Max", "price": 32000000},
    {"id": "DH02", "name": "Tai nghe AirPods Pro", "price": 5500000},
    {"id": "DH03", "name": "MacBook Pro M3 Max", "price": 65000000},
    {"id": "DH04", "name": "Chuot khong day", "price": 450000},
    {"id": "DH05", "name": "Samsung Galaxy S24", "price": 22000000}
]

is_suspicious = False
 
total_revenue = 0
vip_count = 0

for price in orders:
    total_revenue += price["price"]
    if price["price"] >= 15000000:
        vip_count += 1

print(f"Tổng doanh thu: {total_revenue:,} VNĐ")
print(f"Số đơn VIP: {vip_count} đơn")


max_price = orders[0]
min_price = orders[0]

for price in orders[1:]:
    if price["price"] > max_price["price"]:
        max_price = price  
    if price["price"] < min_price["price"]:
        min_price = price  

print(f"Đơn hàng giá trị CAO NHẤT : {price["id"]} - {price["name"]}")
print(f"Đơn hàng giá trị THẤP NHẤT : {price["id"]} - {price["name"]}")

for price in orders:
    if price["price"] > 50000000:
        is_suspicious = True
        print(f"Phát hiện đơn {price['id']} có giá trị {price['price']} VND > 50tr !")
        print(f"KẾT LUẬN CẮM CỜ : Cờ is_suspicious =  {is_suspicious}")        
