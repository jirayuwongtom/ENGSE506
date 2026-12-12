item_prices = [150.0, 45.5, 200.0, 150.0, 10.0]
item_count = len(item_prices)

def calculate_total(prices):
    total = 0.0
    for price in prices:
        total += price
    return total

def apply_discount(total_price, count):
    discount_rate = 0.0
    if count >= 5:
        discount_rate = 0.10
    elif count >= 3:
        discount_rate = 0.05
    else:
        discount_rate = 0.00

    discount_amount = total_price * discount_rate
    net_price = total_price - discount_amount

    return(net_price , discount_rate)

total_before_discount = calculate_total(item_prices)
net_price , discount_rate = apply_discount(total_before_discount , item_count)

print("รายการคำนวญยอดขาย")
print(f"รายการสินค้าราคา: {item_prices}")
print(f"จำนวนสินค้าที่ซื้อ: {item_count} ชิ้น")
print("-" * 40)
print(f"ราคารวมก่อนส่วนลด: {total_before_discount:,.2f} บาท")

if discount_rate > 0:
    print(f"ส่วนลดที่ได้รับ: {discount_rate * 100:.0f}%")
else:
    print("ไม่ได้รับส่วนลด")

print("-" * 40)
print(f"**ราคาสุทธิที่ต้องชำระ: {net_price:,.2f} บาท**")