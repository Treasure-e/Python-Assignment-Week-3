def calculate_discount (price, discount_percent):
    discount_percent = discount_percent / 100

    if discount_percent < 0.2:
        final_price = price
    else:
        final_price = price - (price * discount_percent)
    return final_price
price = int(input("Please enter the original price of the item here:"))
discount_percent = int(input("Enter your discount here in percentage(%):"))

result = calculate_discount(price,discount_percent )
print(f"The final price after applying the discount is: Ksh{result}")
