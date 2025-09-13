# -*- coding: utf-8 -*-
from product import Product

class CartItem:
    """เก็บสินค้า + จำนวน"""
    def __init__(self, product: Product, quantity: int):
        self.product = product
        self.quantity = quantity

    def total_price(self):
        return self.product.price * self.quantity

    def __str__(self):
        return f"{self.product.name} x {self.quantity} = {self.total_price()} บาท"


class Cart:
    def __init__(self):
        self.items = []   # เก็บ CartItem

    def add_product(self, product: Product, quantity: int):
        # ถ้ามีสินค้าอยู่แล้ว ให้เพิ่มจำนวนแทน
        for item in self.items:
            if item.product.id == product.id:
                item.quantity += quantity
                print(f"เพิ่ม {product.name} อีก {quantity} ชิ้น (รวม {item.quantity} ชิ้น)")
                return
        # ถ้ายังไม่มี ให้เพิ่มใหม่
        self.items.append(CartItem(product, quantity))
        print(f"เพิ่ม {product.name} {quantity} ชิ้น เข้าตะกร้า")

    def show_cart(self):
        if not self.items:
            print("ตะกร้าว่างเปล่า")
        else:
            print("\nสินค้าในตะกร้า:")
            for item in self.items:
                print(f"- {item}")
            print("ราคารวมทั้งหมด:", self.total_price(), "บาท")

    def total_price(self):
        return sum(item.total_price() for item in self.items)

    def checkout(self):
        if not self.items:
            print("ไม่สามารถ Checkout ได้: ตะกร้าว่างเปล่า")
            return False
        print("\n--- Checkout ---")
        self.show_cart()
        print("กรุณาชำระเงิน:", self.total_price(), "บาท")
        return True
