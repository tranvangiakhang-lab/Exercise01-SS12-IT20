cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]
header = f"{'STT':<4}| {'Mã SP':<6}| {'Tên Sản Phẩm':<27}| {'SL':<4}| {'Đơn Giá':<17}| {'Thành Tiền':<14}"
print(header)
for index, item in enumerate(cart_items, start=1):
    product_id = item["id"]
    product_name = item["name"]
    quantity = item["number"]
    price = item["price"]
    total_price = quantity * price
    print(f"{index:<4}| {product_id:<6}| {product_name:<27}| {quantity:<4}| {price:<15,}đ | {total_price:<14,}đ")
print("-" * len(header))
total_quantity += item["number"]
print(f"Tong so luong san pham trong gio: {total_quantity}")