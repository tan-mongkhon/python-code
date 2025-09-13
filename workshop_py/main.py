# -*- coding: utf-8 -*-
from product import Product
from cart import Cart

# รายการสินค้า (catalog)
catalog = [
    Product(1, "Laptop", 25000),
    Product(2, "Mouse", 800),
    Product(3, "Keyboard", 1500),
    Product(4, "Monitor", 6000),
]

cart = Cart()

while True:
    print("\n--- เมนูร้านค้า ---")
    print("1. แสดงสินค้า")
    print("2. เพิ่มสินค้าเข้าตะกร้า")
    print("3. แสดงตะกร้า")
    print("4. ชำระเงิน")
    print("5. ออกจากระบบ")

    choice = input("เลือกเมนู: ")

    if choice == "1":
        print("\n--- รายการสินค้า ---")
        for p in catalog:
            print(p)

    elif choice == "2":
        print("\nเลือกสินค้าที่ต้องการ (พิมพ์เลข):")
        for p in catalog:
            print(p)

        pid = int(input("พิมพ์เลขสินค้า: "))
        selected = next((p for p in catalog if p.id == pid), None)

        if selected:
            qty = int(input("ต้องการสินค้า: "))
            if qty > 0:
                cart.add_product(selected, qty)
            else:
                print("กรุณาเพิ่มสินค้า")
                
        else:
            print("ไม่พบสินค้า")

    elif choice == "3":
        cart.show_cart()
    elif choice == "4":
        if cart.checkout():
            pay = float(input("กรอกจำนวนเงินที่จ่าย: "))
            total = cart.total_price()
            if pay >= total:
                change = pay - total
                print(f"ชำระเงินสำเร็จ เงินทอน {change} บาท")
                break
            else:
                print(" เงินไม่พอ ")
    elif choice == "5":
        print("ออกจากระบบแล้ว")
        break

    else:
        print("เลือกเมนูไม่ถูกต้อง กรุณาลองใหม่")
